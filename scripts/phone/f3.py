#!/usr/bin/env python3
"""Everyday work with the F3 from WSL: state, health, pictures and pages.

  f3.py health               build, slot, services, crashes, denials, GPU faults, battery
  f3.py save NAME            remember settings, volumes and ringer mode
  f3.py compare NAME         show what differs from the saved state
  f3.py restore NAME         put the differences back
  f3.py mute                 lowest volume for every stream, checked afterwards
  f3.py shot FILE [URL]      wake the phone, open the URL if given, save a picture
  f3.py run SCRIPT [ARG...]  run a local script on the phone as root
  f3.py sh COMMAND...        run one command

Set ADB for another adb. Saved states stay in ~/.cache/alioth-phone, outside Git: they hold private data.
"""
import fcntl
import json
import os
import shlex
import subprocess
import sys
import time

ADB = os.environ.get('ADB') or ('/mnt/d/platform-tools/adb.exe' if os.path.exists('/mnt/d/platform-tools/adb.exe') else 'adb')
CACHE = os.path.expanduser('~/.cache/alioth-phone')
STREAMS = {1: 'system', 2: 'ring', 3: 'media', 4: 'alarm', 5: 'notification'}
SCALES = ('window_animation_scale', 'transition_animation_scale', 'animator_duration_scale')
# These change by themselves and say nothing about a test.
NOISE = ('boot_count', 'global/last_', 'secure/last_', 'next_alarm', 'timestamp', 'config_update', 'usage_', 'system/volume_')


def adb(*args, data=None, timeout=60, binary=False):
    """One call at a time: parallel ones can hang the Windows adb server."""
    os.makedirs(CACHE, exist_ok=True)
    with open(f'{CACHE}/lock', 'w') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            out = subprocess.run([ADB, *args], input=data if data is not None else b'', capture_output=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            sys.exit(f'adb gave no answer within {timeout} s: check the cable, or restart the adb server')
    if out.returncode and not out.stdout:
        sys.exit(out.stderr.decode('utf-8', 'replace').strip() or f'adb failed with {out.returncode}')
    return out.stdout if binary else out.stdout.decode('utf-8', 'replace').replace('\r', '')


def shell(command, **kw):
    return adb('shell', command, **kw)


def root(script, args=(), **kw):
    """Runs a script as root through stdin, so no quoting can break it."""
    head = 'set -- ' + ' '.join(map(shlex.quote, args)) + '\n' if args else ''
    return adb('shell', 'su -c sh', data=(head + script + '\n').encode(), **kw)


def state():
    result = {}
    for table in ('system', 'secure', 'global'):
        for line in shell(f'settings list {table}').splitlines():
            key, _, value = line.partition('=')
            result[f'{table}/{key}'] = value
    for number, name in STREAMS.items():
        text = shell(f'cmd media_session volume --stream {number} --get')
        result[f'volume/{name}'] = text.split('volume is ')[-1].split(' ')[0] if 'volume is ' in text else '?'
    return result


def volumes():
    return {name: value for name, value in ((n.split('/')[1], v) for n, v in state().items() if n.startswith('volume/'))}


def set_volumes(wanted):
    """Needs root: without it Android ignores the request and reports no error."""
    root('\n'.join(f'cmd media_session volume --stream {n} --set {wanted[name]} >/dev/null 2>&1' for n, name in STREAMS.items() if wanted.get(name, '?') != '?'))
    time.sleep(1)


def differences(old, now):
    return [k for k in sorted(old.keys() | now.keys()) if old.get(k) != now.get(k) and not any(n in k for n in NOISE)]


def restore(old):
    changed = differences(old, state())
    lines = []
    for key in changed:
        table, name = key.split('/', 1)
        if table != 'volume':
            value = old.get(key)
            if value is None and name in SCALES:
                # The window manager keeps its last speed when the value only disappears.
                lines.append(f'settings put {table} {name} 1; sleep 1')
            lines.append(f'settings put {table} {name} {shlex.quote(value)}' if value is not None else f'settings delete {table} {name}')
    if lines:
        root('\n'.join(lines))
    # Twice, because a changed ringer mode moves the volumes.
    for _ in range(2):
        set_volumes({k.split('/')[1]: v for k, v in old.items() if k.startswith('volume/')})
    left = differences(old, state())
    print(f'{len(changed)} differences, {len(left)} left' + ''.join(f'\n{k}: {old.get(k)}' for k in left))
    return 1 if left else 0


def mute():
    # An alarm cannot go below 1. Every other stream has to be silent.
    set_volumes({name: 1 if name == 'alarm' else 0 for name in STREAMS.values()})
    loud = [f'{k}={v}' for k, v in volumes().items() if v != ('1' if k == 'alarm' else '0')]
    if loud:
        sys.exit('NOT muted: ' + ', '.join(loud))
    print('muted')


def health():
    print(root(r'''
echo "build    $(getprop ro.build.version.incremental)  slot $(getprop ro.boot.slot_suffix)  kernel $(uname -r)  SELinux $(getenforce)"
echo "uptime  $(uptime | sed 's/,.*load/  load/')"
b=/sys/class/power_supply/battery; echo "battery  $(cat $b/capacity) %  $(($(cat $b/temp) / 10)) C  $(cat $b/status)"
echo "failed   $(getprop | grep -E 'init\.svc\.' | grep -vE 'running|stopped' | sed 's/.*svc\.\([^]]*\).*\[\(.*\)\]/\1=\2/' | tr '\n' ' ')"
echo "tombstones in the last day: $(find /data/tombstones -type f -mtime -1 ! -name '*.pb' | wc -l)"
echo "app crashes in the log:     $(logcat -b crash -d | grep -c 'FATAL EXCEPTION')"
echo "GPU faults since start:     $(dmesg | grep -ciE 'kgsl.*(fault|hang)')"
echo "denials in the log:"; logcat -d -b all 2>/dev/null | grep 'avc: *denied' | grep -oE 'scontext=[^ ]* tcontext=[^ ]* tclass=[^ ]*' | sort | uniq -c | sort -rn | head -5
''').rstrip())


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        return print(__doc__.strip())
    command, args = argv[0], argv[1:]
    if command == 'health':
        health()
    elif command in ('save', 'compare', 'restore') and len(args) == 1:
        path = f'{CACHE}/{os.path.basename(args[0])}.json'
        if command == 'save':
            now = state()
            with open(path, 'w') as f:
                json.dump(now, f)
            return print(f'saved {len(now)} values')
        with open(path) as f:
            old = json.load(f)
        if command == 'restore':
            return restore(old)
        now = state()
        changed = differences(old, now)
        for key in changed:
            print(f'{key}: {str(old.get(key))[:60]} -> {str(now.get(key))[:60]}')
        print(f'{len(changed)} differences')
        return 1 if changed else 0
    elif command == 'mute':
        mute()
    elif command == 'shot' and args:
        shell('input keyevent KEYCODE_WAKEUP; wm dismiss-keyguard')
        if len(args) > 1:
            shell('am start -a android.intent.action.VIEW -d ' + shlex.quote(args[1]))
            time.sleep(6)
        picture = adb('exec-out', 'screencap', '-p', binary=True)
        if not picture.startswith(b'\x89PNG'):
            sys.exit('no picture received')
        with open(args[0], 'wb') as f:
            f.write(picture)
        print(f'{args[0]}: {len(picture) // 1024} KB')
    elif command == 'run' and args:
        with open(args[0]) as f:
            print(root(f.read(), args[1:], timeout=600), end='')
    elif command == 'sh' and args:
        print(shell(' '.join(args)), end='')
    else:
        sys.exit(__doc__.strip())


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
