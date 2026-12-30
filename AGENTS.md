# Alioth workhub

Notes for POCO F3 (alioth) development on Synkaeon Android 17. Until December 28, 2026 it was based on
Evolution X, a separate project.
[CURRENT_STATE.md](CURRENT_STATE.md) has the state and the page for each topic;
[INDEX.yaml](INDEX.yaml) helps when the topic is unclear. Read the page a task needs, not all of them.

## Good to know

- `~/synkaeon` holds many separate Git repositories. Push device, vendor and kernel
  commits to both Synkaeon-Devices (`cnb`) and PocoF3Releases (`aosp-17`).
- In `frameworks/base` and `hardware/interfaces`, a local recovery commit sits on top of the published ones. Put
  new commits below it, and push a commit ID there, because pushing `HEAD` would publish it.
- The lunch target is `lineage_alioth-cp4a-user`. One module builds in minutes, a ROM in hours.
- The vendor files are prebuilt. Kernel and HAL interfaces may grow, but the ones these files use must stay.
- `hardware/xiaomi` is not part of Synkaeon, so a fix offered there has to work without it.
- `SECURITY.md` and `docs/security/threat-model.md` tell security scanners what counts as a finding. Update
  them with every new exported component, service, device node or accepted risk.
- [Ready indexes](operations/repoindex.md) find old Android and Qualcomm code faster than searching the trees.

## How to work

- Aim for the result the maintainer wants, not only the literal words.
- Fix a fault you find in the code you are working on. Mention larger, unrelated work at the end.
- Test as much as a mistake would cost: a text needs a look, while drivers, charging and startup need proof on
  the phone. When a test shows something odd, follow it up; that is how real faults turn up here.
- Say what was measured on the phone, only built, or only read, so nobody relies on an untested fix.
- Run independent work side by side. Large builds and 3D or browser tests share the maintainer's PC, so
  keep it usable, unless they ask for full speed.
- Make one commit per change, with translations apart, so each can be taken or dropped alone.

## Decide yourself

The maintainer does not want to be asked about routine steps. Choose, do the work, commit it, push finished
and checked commits, and report what you chose. When two ways are close, take the one that is easier to undo.

Stop for an OK only where nothing can bring it back or other people see it at once: wiping data, installing or
flashing the phone, publishing a post or release, deleting work
that is not yours, and sound that can be heard. "Build and install it" is the OK for all of its steps.
Collect such points and bring them up once, at the end, with your recommendation.

A protection the phone applies by itself gets a switch, because users want to decide without root.

Skills: `alioth-device-test` for the phone, `aosp-wsl` for Android source work, `alioth-resume` when the
state is unclear. For this repository see [maintenance](operations/maintenance.md); check it with
`python3 scripts/check.py`.
