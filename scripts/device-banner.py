#!/usr/bin/env python3
"""Makes the Synkaeon release banner of a device as a 4K picture.

  device-banner.py CODENAME [CODENAME ...]   devices that are in Synkaeon/OTA
  device-banner.py all                       every device with an entry there
  device-banner.py CODENAME --image phone.png --name "POCO X / REDMI Y" --maintainer NAME

Same layout as .github/announce.py in Synkaeon/OTA, drawn as vectors so that it stays sharp.
Needs Python 3.9+, Chrome (or Chromium/Edge) and internet. No Python packages.
"""
import argparse, base64, html, io, json, math, os, random, re, shutil, subprocess, sys, tarfile, tempfile, textwrap
import urllib.error, urllib.parse, urllib.request
from pathlib import Path

RAW = "https://raw.githubusercontent.com/Synkaeon/OTA/cnb/"
LOGO = "https://raw.githubusercontent.com/Synkaeon/.github/main/profile/Banner.svg"
W, H, LEFT, CX, CY, RING = 1280, 720, 590, 292, 360, 280
WSL = "microsoft" in os.uname().release.lower() if hasattr(os, "uname") else False


def get(url):
    try:
        return urllib.request.urlopen(url, timeout=30).read()
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def entry(folder, codename):
    data = get(f"{RAW}{folder}/{urllib.parse.quote(codename)}.json")
    return ((json.loads(data).get("response") or [None])[0] or {}) if data else {}


def codenames():
    # From the archive, because the API turns away many requests without a login.
    data = get("https://codeload.github.com/Synkaeon/OTA/tar.gz/refs/heads/cnb")
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        return sorted(Path(n).stem for n in tar.getnames() if re.search(r"/devices/[^/]+\.json$", n))


def windows_env(name):
    out = subprocess.run(["cmd.exe", "/c", f"echo %{name}%"], capture_output=True, text=True, cwd="/mnt/c").stdout.strip()
    return Path(subprocess.run(["wslpath", out], capture_output=True, text=True, check=True).stdout.strip())


def browser():
    tails = ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe")
    roots = ["/mnt/c/Program Files", "/mnt/c/Program Files (x86)"] if WSL else \
        [os.environ[k] for k in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA") if k in os.environ]
    paths = [os.environ.get("CHROME", "")] + [f"{r}/{t}" for t in tails for r in roots]
    paths += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    paths += [shutil.which(n) or "" for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")]
    for path in paths:
        if path and os.path.exists(path):
            return path
    sys.exit("No Chrome, Chromium or Edge found. Set CHROME to its path.")


def picture(data):
    """Type and size of a PNG, WebP or JPEG."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "png", int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        n = lambda a, b: int.from_bytes(data[a:b], "little")
        if data[12:16] == b"VP8X":
            return "webp", n(24, 27) + 1, n(27, 30) + 1
        if data[12:16] == b"VP8L":
            return "webp", (n(21, 25) & 0x3FFF) + 1, (n(21, 25) >> 14 & 0x3FFF) + 1
        return "webp", n(26, 28) & 0x3FFF, n(28, 30) & 0x3FFF
    sys.exit("The phone picture must be a PNG or WebP with a transparent background")


def lights(codename, t):
    """The streaks and the ring at one moment of the animation."""
    dice = random.Random(codename)
    out = ""
    for _ in range(230):
        a, start, laps, power = dice.uniform(0, 2 * math.pi), dice.random(), dice.choice((1, 1, 2)), dice.uniform(.5, 1)
        tint = dice.choice(((156, 146, 255), (244, 245, 250), (91, 79, 214)))
        p = (start + laps * t) % 1
        near, far = 150 + 900 * p ** 1.7, 150 + 900 * min(1, p + .05) ** 1.7
        color = ",".join(str(int(c * power * math.sin(math.pi * p) ** .7)) for c in tint)
        out += (f'<line x1="{CX + math.cos(a) * near:.3f}" y1="{CY + math.sin(a) * near:.3f}" x2="{CX + math.cos(a) * far:.3f}" '
                f'y2="{CY + math.sin(a) * far:.3f}" stroke="rgb({color})" stroke-width="{1 + round(4 * p) / 2}"/>')
    r, head = RING - 1, 360 * t - 60
    at = lambda d, r=r: (CX + math.cos(math.radians(d)) * r, CY + math.sin(math.radians(d)) * r)
    out += f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="rgb(58,52,112)" stroke-width="2"/>'
    for i in range(240):
        k = (i / 239) ** 2
        (x1, y1), (x2, y2) = at(head - 110 + i * 110 / 240), at(head - 110 + (i + 1.4) * 110 / 240)
        out += (f'<path d="M{x1:.3f} {y1:.3f}A{r} {r} 0 0 1 {x2:.3f} {y2:.3f}" fill="none" '
                f'stroke="rgb({int(190 * k)},{int(183 * k)},{int(255 * k)})" stroke-width="4"/>')
    x, y = at(head, RING)
    return out + f'<circle cx="{x}" cy="{y}" r="7" fill="#fff"/>'


# The strongest color of the phone, as announce.py picks it, for the glow behind it.
ACCENT = """<script>(async()=>{const m=new Image();m.src=document.querySelector('image').getAttribute('href');await m.decode();
const c=document.createElement('canvas');c.width=c.height=48;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(m,0,0,48,48);
const d=x.getImageData(0,0,48,48).data,w=Array(24).fill(0);for(let i=0;i<d.length;i+=4){const r=d[i]/255,g=d[i+1]/255,b=d[i+2]/255,v=Math.max(r,g,b),k=v-Math.min(r,g,b);
if(d[i+3]>200&&k){let h=v==r?(g-b)/k:v==g?2+(b-r)/k:4+(r-g)/k;h=((h/6)%1+1)%1;w[Math.floor(h*24)%24]+=(k/v)**2*v}}
const t=Math.max(...w);if(t<20)return;const h=(w.indexOf(t)+.5)/4,f=n=>{const k=(n+h)%6;return Math.floor((1-.75*Math.max(0,Math.min(k,4-k,1)))*255)};
document.querySelectorAll('#a stop').forEach(s=>s.setAttribute('stop-color',`rgb(${f(5)},${f(3)},${f(1)})`))})()</script>"""


def page(codename, info, phone, logo, frame):
    defs = re.search(r"<defs>(.*?)</defs>", logo, re.S)[1]
    paths = "".join(re.findall(r"<path .*?/>", logo, re.S))
    svg = lambda body, d="": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs>{d}</defs>{body}</svg>'
    glow = lambda i, c, o: (f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/>'
                            f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    back = svg(f'<rect width="{W}" height="{H}" fill="#0A0A0F"/><ellipse cx="{CX - 90}" cy="{CY + 150}" rx="520" ry="430" fill="url(#a)"/>'
               f'<ellipse cx="{CX + 130}" cy="{CY - 190}" rx="560" ry="420" fill="url(#v)"/>',
               glow("a", "#9C92FF", .42) + glow("v", "#5B4FD6", .6))
    whole = f'x="-60" y="-60" width="{W + 120}" height="{H + 120}"'
    light = svg(f'<g style="isolation:isolate"><rect {whole} fill="#000"/>{lights(codename, frame / 120)}'
                f'<rect {whole} fill="url(#c)" style="mix-blend-mode:multiply"/></g>',
                f'<linearGradient id="c" gradientUnits="userSpaceOnUse" x1="{LEFT - 60}" x2="{LEFT + 5}" y1="0" y2="0">'
                '<stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#3c3c3c"/></linearGradient>')

    names = [n.strip() for n in info["device"].split("/") if n.strip()]
    if " " not in names[0] and info.get("oem"):
        names[0] = f'{info["oem"]} {names[0]}'
    lines = [(line.rstrip(" -"), "#F4F5FA") for line in textwrap.wrap(names[0], 18)[:2]]
    lines = (lines + [(name, "#9C92FF") for name in names[1:3]])[:3]
    size = min(76, int(1050 / max(len(line) for line, _ in lines)))
    by = codename + (f'  •  Maintained by {info["maintainer"]}' if info.get("maintainer") else "")
    small, step = min(30, int(1150 / len(by))), int(size * 1.12)
    y, text = (222 + 566 - step * len(lines) - small - 6) // 2 + int(size * .86), ""
    for line, fill in lines:
        text += f'<text x="{LEFT}" y="{y}" font-size="{size}" font-weight="800" fill="{fill}">{html.escape(line)}</text>'
        y += step
    text += f'<text x="{LEFT}" y="{y - int(size * .86) + small + 6}" font-size="{small}" font-weight="500" fill="#C9CBD8">{html.escape(by)}</text>'
    x = LEFT
    for label, solid in ((f'Synkaeon {info["version"]}', True), (f'Android {info["android"]}', False)):
        w = 54 + 15.5 * len(label)
        text += (f'<path d="M{x + 14} 588H{x + w + 14}L{x + w} 640H{x}Z" fill="{"#9C92FF" if solid else "none"}" stroke="#9C92FF" stroke-width="2"/>'
                 f'<text x="{x + w / 2 + 7}" y="624" font-size="27" font-weight="700" text-anchor="middle" '
                 f'fill="{"#0A0A0F" if solid else "#C9C4FF"}">{html.escape(label)}</text>')
        x += w + 26

    image = shadow = ""
    if phone:
        kind, pw, ph = picture(phone)
        s = min(410 / pw, 480 / ph)
        pw, ph = pw * s, ph * s
        image = (f'<image href="data:image/{kind};base64,{base64.b64encode(phone).decode()}" x="{CX - pw / 2}" y="{CY - ph / 2}" '
                 f'width="{pw}" height="{ph}" transform="rotate(-5 {CX} {CY})"/>')
        shadow = f'<g transform="translate(6 20)" filter="url(#sh)">{image}</g>'
        defs += ('<filter id="sh" x="-50%" y="-50%" width="200%" height="200%" color-interpolation-filters="sRGB">'
                 '<feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .6667 0"/><feGaussianBlur stdDeviation="24"/></filter>')
    front = svg(f'{shadow}<g transform="translate({LEFT - 6} 116) scale(.8)">{paths}</g><g class="t">{text}</g>{image}', defs)
    return f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@1,14..32,500..800&display=block">
<style>html,body{{margin:0;background:#0A0A0F;overflow:hidden}}html,body,body>div{{width:{W}px;height:{H}px}}body>div{{position:absolute;inset:0}}
svg{{width:100%;height:100%;display:block;overflow:hidden}}.l{{mix-blend-mode:plus-lighter}}.b{{filter:blur(12px)}}
.t text{{font-family:Inter;font-style:italic;font-optical-sizing:none;font-variation-settings:"opsz" 14}}</style>
<div>{back}</div><div class="l">{light}</div><div class="l b">{light}</div><div>{front}</div>{ACCENT if phone else ""}'''


def shoot(chrome, source, target, scale):
    """Lets the browser draw the page into a PNG."""
    base = windows_env("TEMP") if WSL else None
    work = Path(tempfile.mkdtemp(prefix="synkaeon-banner-", dir=base))
    native = lambda p: subprocess.run(["wslpath", "-w", str(p)], capture_output=True, text=True, check=True).stdout.strip() if WSL else str(p)
    try:
        (work / "banner.html").write_text(source, encoding="utf-8")
        url = "file:///" + urllib.parse.quote(native(work / "banner.html").replace("\\", "/").lstrip("/"), safe="/:")
        subprocess.run([chrome, "--headless=new", "--no-first-run", "--hide-scrollbars", f"--user-data-dir={native(work / 'profile')}",
                        f"--window-size={W},{H}", f"--force-device-scale-factor={scale}", "--virtual-time-budget=6000",
                        f"--screenshot={native(work / 'banner.png')}", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                       timeout=90, cwd=work)
        if not (work / "banner.png").exists():
            sys.exit("The browser did not make a picture")
        shutil.copyfile(work / "banner.png", target)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("codename", nargs="+", help='codenames, or "all"')
    ask.add_argument("--image", help="phone picture, PNG or WebP with a transparent background")
    ask.add_argument("--name", help='device names, separated by " / "')
    ask.add_argument("--maintainer")
    ask.add_argument("--version", help="Synkaeon version")
    ask.add_argument("--android", help="Android version")
    ask.add_argument("--frame", type=int, default=59, help="moment of the animation, 0 to 119 (default 59)")
    ask.add_argument("--scale", type=int, default=3, help="3 = 3840x2160 (default), 2 = 2560x1440")
    ask.add_argument("-o", "--out", help="folder for the pictures (default: the desktop)")
    o = ask.parse_args()
    devices = codenames() if o.codename == ["all"] else o.codename
    if len(devices) > 1 and (o.image or o.name or o.maintainer):
        ask.error("--image, --name and --maintainer are for one device")
    if o.out:
        out = Path(o.out)
        out.mkdir(parents=True, exist_ok=True)
    else:
        out = (windows_env("USERPROFILE") if WSL else Path.home()) / "Desktop"
        out = out if out.is_dir() else Path.cwd()
    chrome, logo, failed = browser(), get(LOGO).decode(), 0
    for codename in devices:
        info, build = entry("devices", codename), entry("builds", codename)
        found = re.search(r"-(\d+)(\.\d+)?-", build.get("filename", ""))
        info["version"] = o.version or build.get("version") or "1.0"
        info["android"] = o.android or (found[1] if found else "17")
        info["device"] = o.name or info.get("device")
        info["maintainer"] = o.maintainer or info.get("maintainer")
        if not info["device"]:
            print(f"{codename}: not in Synkaeon/OTA yet, so give it a --name", file=sys.stderr)
            failed += 1
            continue
        phone = Path(o.image).read_bytes() if o.image else get(f"{RAW}images/{urllib.parse.quote(codename)}.webp")
        target = out / f"{codename} Synkaeon {info['version']} banner {'4K' if o.scale == 3 else f'{W * o.scale}x{H * o.scale}'}.png"
        shoot(chrome, page(codename, info, phone, logo, o.frame), target, o.scale)
        note = ""
        if not phone:
            note = "  (no phone picture found, use --image)"
        else:
            _, pw, ph = picture(phone)
            need = min(410 / pw, 480 / ph) * o.scale
            if need > 1.3:
                note = f"  (phone picture is only {pw}x{ph} and gets enlarged {need:.1f}x: a bigger --image looks sharper)"
        print(f"{target}{note}", flush=True)
    return failed


sys.exit(1 if main() else 0)
