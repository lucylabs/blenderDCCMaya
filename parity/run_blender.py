"""Run scenarios in headless Blender with the extension (one Blender process per scenario, several in parallel).

    python3 parity/run_blender.py [-k pattern[,pattern]] [-j 8] [--no-adapters] [--blender PATH]

Uses a sandboxed user folder (BLENDER_USER_RESOURCES; the extension symlinked into extensions/user_default), never
the user's Blender config. Writes parity/out/<name>.json and parity/out/logs/<name>.log.
"""

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

BLENDER = os.path.expanduser("~/apps/blender-5.2.4-linux-x64/blender")
KIT = os.path.join(os.path.dirname(common.HERE), "kit", "src", "allset")
SANDBOX = os.environ.get("PARITY_SANDBOX", "/tmp/claude-1000/-DATA-lucylabs-experiments-BlenderDCC/"
                         "bf4d9ce2-14ef-4f0e-9645-ac5c38a9b0b6/scratchpad/parity")


def sandbox():
    ext = os.path.join(SANDBOX, "userres", "extensions", "user_default")
    os.makedirs(ext, exist_ok=True)
    link = os.path.join(ext, "allset")
    if os.path.islink(link) and os.readlink(link) != KIT:
        os.unlink(link)
    if not os.path.lexists(link):
        os.symlink(KIT, link)
    return os.path.join(SANDBOX, "userres")


def run_one(blender, userres, name, path, no_adapters, timeout, fmt=None):
    """One Blender process: the scenario's shim run, or (``fmt``) the kit's import of the file Maya wrote."""
    row = "%s@%s" % (name, fmt) if fmt else name
    out = os.path.join(common.OUT, row + ".json")
    log = os.path.join(common.OUT, "logs", row + ".log")
    if os.path.exists(out):
        os.remove(out)
    env = dict(os.environ, BLENDER_USER_RESOURCES=userres, __GLX_VENDOR_LIBRARY_NAME="mesa",
               LIBGL_ALWAYS_SOFTWARE="1", CUDA_VISIBLE_DEVICES="")
    cmd = [blender, "-b", "--factory-startup", "-noaudio", "--python-exit-code", "1",
           "--python", os.path.join(common.HERE, "blender_child.py"), "--", path, out]
    if no_adapters:
        cmd.append("--no-adapters")
    if fmt:
        cmd += ["--import", fmt]
    try:
        with open(log, "w") as fh:
            subprocess.run(cmd, env=env, stdout=fh, stderr=subprocess.STDOUT, timeout=timeout)
    except subprocess.TimeoutExpired:
        pass
    if not os.path.exists(out):
        common.write_json(out, {"scenario": row, "app": "blender", "status": "error",
                                "error": "Blender crashed or timed out (see out/logs/%s.log)" % row})
    with open(out) as fh:
        d = json.load(fh)
    return row, d.get("status"), d.get("error") or ", ".join(d.get("unsupported") or [])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-k", help="only scenarios whose name contains this (comma: any of several)")
    ap.add_argument("-j", type=int, default=8, help="parallel Blender processes (default 8)")
    ap.add_argument("--no-adapters", action="store_true", help="shim only: no stand-ins for missing commands")
    ap.add_argument("--blender", default=BLENDER)
    ap.add_argument("--timeout", type=int, default=600)
    args = ap.parse_args()
    os.makedirs(os.path.join(common.OUT, "logs"), exist_ok=True)
    userres = sandbox()
    jobs = common.scenario_files(args.k)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.j) as ex:
        futs = []
        for n, p in jobs:
            parity = common.header(p)[1]
            if not parity.get("io_only"):
                futs.append(ex.submit(run_one, args.blender, userres, n, p, args.no_adapters, args.timeout))
            for fmt in common.import_formats(parity):     # file interop rows "<name>@<fmt>"
                futs.append(ex.submit(run_one, args.blender, userres, n, p, args.no_adapters, args.timeout, fmt))
        for f in concurrent.futures.as_completed(futs):
            name, status, err = f.result()
            print("%-28s %s %s" % (name, status, err or ""), flush=True)


if __name__ == "__main__":
    main()
