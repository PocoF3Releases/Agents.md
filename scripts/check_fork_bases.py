#!/usr/bin/env python3
"""Report how far each maintained fork is behind its upstream base.

Reads the source ledger (state/repositories.yaml) and the unmodified Evolution X
manifest in ANDROID_ROOT/.repo/manifests (local_manifests are ignored, so each
path resolves to the project our fork replaces). Paths outside that manifest use
STANDALONE below. For each fork it fetches the upstream branch into the
checkout as refs/remotes/upstream-check/<branch> (no working-tree change) and
compares that branch with the published fork revision recorded in the ledger.
Local overlays are outside the comparison.

  scripts/check_fork_bases.py [--android-root ~/synkaeon] [--only PATH ...]
Exit status: 0 when all primary comparisons pass, 1 when a fork is behind,
2 when a primary comparison could not be completed.
"""
import argparse
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/"
# Upstreams for forks that the Evolution X manifest does not carry.
# Older branches are listed only to identify where an un-rebased fork sits.
STANDALONE = {
    "kernel/xiaomi/sm8250": (GH + "LineageOS/android_kernel_qcom_sm8250", ["lineage-20"]),
    "device/xiaomi/alioth": (GH + "LineageOS/android_device_xiaomi_alioth", ["lineage-24.0", "lineage-23.2"]),
    "device/xiaomi/sm8250-common": (GH + "LineageOS/android_device_xiaomi_sm8250-common", ["lineage-24.0", "lineage-23.2"]),
    "hardware/xiaomi": (GH + "LineageOS/android_hardware_xiaomi", ["lineage-24.0", "lineage-23.2"]),
    "vendor/xiaomi/alioth": (GH + "TheMuppets/proprietary_vendor_xiaomi_alioth", ["lineage-24.0", "lineage-23.2"]),
    "vendor/xiaomi/sm8250-common": (GH + "TheMuppets/proprietary_vendor_xiaomi_sm8250-common", ["lineage-24.0", "lineage-23.2"]),
}
NO_UPSTREAM = {"device/xiaomi/camera", "vendor/xiaomi/camera", ".repo/local_manifests"}


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip() or f"git {' '.join(args)} failed")
    return r.stdout.strip()


def manifest_projects(root):
    mdir = os.path.join(root, ".repo", "manifests")
    base = git(mdir, "remote", "get-url", "origin").rsplit("/", 1)[0] + "/"
    remotes, default, projects = {}, {}, {}

    def load(name):
        for el in ET.parse(os.path.join(mdir, name)).getroot():
            if el.tag == "include":
                load(el.get("name"))
            elif el.tag == "remote":
                fetch = el.get("fetch")
                if fetch.startswith(".."):
                    fetch = base.rsplit("/", 2)[0] + "/" + fetch[2:].lstrip("/")
                remotes[el.get("name")] = (fetch.rstrip("/"), el.get("revision"))
            elif el.tag == "default":
                default.update(el.attrib)
            elif el.tag == "project":
                projects[el.get("path") or el.get("name")] = el.attrib
    load("default.xml")
    out = {}
    for path, p in projects.items():
        fetch, rrev = remotes[p.get("remote", default.get("remote"))]
        rev = p.get("revision") or rrev or default.get("revision")
        rev = rev[len("refs/heads/"):] if rev.startswith("refs/heads/") else rev
        out[path] = (f"{fetch}/{p['name']}", [rev])
    return out


def check(root, path, url, branches, fork_tip):
    repo = os.path.join(root, path)
    try:
        top = git(repo, "rev-parse", "--show-toplevel")
        if os.path.realpath(top) != os.path.realpath(repo):
            return {b: "path is not an independent checkout" for b in branches}
        git(repo, "cat-file", "-e", fork_tip + "^{commit}")
    except RuntimeError:
        return {b: "checkout or recorded fork commit unavailable" for b in branches}

    res = {}
    for b in branches:
        src = b if b.startswith("refs/") else f"refs/heads/{b}"
        ref = "refs/remotes/upstream-check/" + src.split("/", 2)[2]
        try:
            git(repo, "fetch", "-q", "--no-tags", url, f"+{src}:{ref}")
        except RuntimeError as e:
            res[b] = f"fetch failed: {e}".splitlines()[0]
            continue
        try:
            mb = git(repo, "merge-base", fork_tip, ref)
            behind, ahead = git(repo, "rev-list", "--left-right", "--count",
                                f"{ref}...{fork_tip}").split()
            res[b] = (int(behind), int(ahead), mb[:12])
        except (RuntimeError, ValueError):
            res[b] = "shared ancestry or commit counts unavailable"
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--android-root", default=os.path.expanduser("~/synkaeon"))
    ap.add_argument("--only", nargs="+")
    args = ap.parse_args(argv)
    try:
        with open(os.path.join(HERE, "..", "state", "repositories.yaml"), encoding="utf-8") as file:
            ledger = yaml.safe_load(file)
        sources = {path: record["refs"][record["selected_ref"]]
                   for record in ledger["repositories"]
                   if record.get("role") in ("build_source", "required_camera_prebuilts")
                   for path in record["source_tree_paths"]}
        paths = tuple(dict.fromkeys(args.only or sources))
        unknown = set(paths) - sources.keys()
        if unknown:
            ap.error("unknown source path(s): " + ", ".join(sorted(unknown)))
        if not paths:
            ap.error("the source ledger has no build paths")

        needs_manifest = any(path not in STANDALONE and path not in NO_UPSTREAM for path in paths)
        manifest = manifest_projects(args.android_root) if needs_manifest else {}
    except (OSError, RuntimeError, ET.ParseError, yaml.YAMLError, KeyError, TypeError) as exc:
        print(f"Cannot load source routes: {exc}", file=sys.stderr)
        return 2

    verified, behind, incomplete, standalone = 0, 0, 0, 0
    for path in paths:
        if path in NO_UPSTREAM:
            standalone += 1
            print(f"{path}: standalone (no upstream base)")
            continue
        route = STANDALONE.get(path) or manifest.get(path)
        if not route:
            incomplete += 1
            print(f"{path}: no upstream mapping")
            continue
        url, branches = route
        for branch, result in check(args.android_root, path, url, branches, sources[path]).items():
            primary = branch == branches[0]
            label = f"{path}: {url.removeprefix(GH)} {branch}"
            if isinstance(result, str):
                incomplete += int(primary)
                print(f"{label}: {result}")
                continue
            n_behind, n_ahead, base = result
            verified += int(primary)
            behind += int(primary and n_behind > 0)
            tag = "BEHIND" if n_behind else "current"
            print(f"{label}: {tag} behind={n_behind} ours={n_ahead} base={base}")
    print(f"\nPrimary comparisons: {verified} verified, {behind} behind, "
          f"{incomplete} incomplete. {standalone} standalone.")
    if incomplete:
        return 2
    return int(bool(behind))


if __name__ == "__main__":
    sys.exit(main())
