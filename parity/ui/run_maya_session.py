#!/usr/bin/env python3
"""ONE persistent GUI Maya session for the UI recorders (replaces run_maya_ui.py's restart-per-hang loop; the user
asked that Maya stop reopening on their screen).

Maya is launched once (display :0, scratch MAYA_APP_DIR, crash reporting / analytics off) with
maya_session_boot.py: a local command port (Unix socket UIREC_PORT) and a Qt timer that records and cancels modal
dialogs. This runner execs a recorder module in that session once (its ``prepare(env)`` reads the menus) and then
sends one target at a time (``one(target)``, which appends its JSON line itself). Between targets the recorder resets
with ``cmds.file(new=True, force=True)`` and closes what the target opened. Maya is restarted only when it crashed
or a target got no answer for --hang seconds (default 120); both are logged (out/session.log) and the target is
recorded as "maya exited" / "modal / hang". Help / About / web items are skipped by the recorders.

    python3 run_maya_session.py --script tool_settings_record.py --targets t.json --out <dir> --result maya_tools.jsonl
    python3 run_maya_session.py --quit          # close the port and Maya when completely done
"""

import argparse
import json
import os
import socket
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORT = os.environ.get("UIREC_PORT", "/tmp/claude-1000/maya_uirest.sock")
NO_REPORTS = {"MAYA_DISABLE_CER": "1", "MAYA_DISABLE_CIP": "1", "MAYA_DISABLE_ADP": "1", "MAYA_DISABLE_CLIC_IPM": "1"}


def maya_pids():
    out = subprocess.run(["pgrep", "-f", "^/usr/autodesk/maya2027/bin/maya.bin"], capture_output=True, text=True).stdout
    return [int(p) for p in out.split()]


def kill_maya():
    for p in maya_pids():
        try:
            os.kill(p, 9)
        except OSError:
            pass


def send(code, timeout):
    """Run ``code`` in Maya through the port; returns Maya's reply text, or None on no answer within ``timeout``."""
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect(PORT)
        s.sendall(("exec(%r, globals())" % code).encode() + b"\n")
        data = b""
        while True:
            b = s.recv(65536)
            if not b:
                break
            data += b
            if data.endswith(b"\n") or b"\x00" in data:
                break
        return data.decode(errors="replace").strip("\x00\n")
    except socket.timeout:
        return None
    finally:
        s.close()


def alive(timeout=5):
    try:
        return send("pass", timeout) is not None
    except OSError:
        return False


MAYA_ENV = {}       # --maya-env KEY=VALUE: extra launch environment (MtoA: MAYA_MODULE_PATH, ARNOLD_ADP_*)


def launch(app_dir, log):
    env = dict(os.environ, DISPLAY=":0", __GLX_VENDOR_LIBRARY_NAME="nvidia", TMPDIR="/tmp", MAYA_APP_DIR=app_dir,
               UIREC_PORT=PORT, **NO_REPORTS, **MAYA_ENV)
    cmd = 'python("import sys; sys.path.insert(0, \\"%s\\"); import maya_session_boot")' % HERE
    subprocess.Popen(["maya", "-command", cmd], env=env, stdout=open(log, "a"), stderr=subprocess.STDOUT,
                     start_new_session=True)
    t0 = time.time()
    while time.time() - t0 < 300:
        time.sleep(3)
        if os.path.exists(PORT) and alive():
            return True
    return False


def ensure(app_dir, out, note):
    if maya_pids() and os.path.exists(PORT) and alive():
        return
    kill_maya()
    with open(out / "session.log", "a") as f:
        f.write("%s launch Maya (%s)\n" % (time.strftime("%H:%M:%S"), note))
    if not launch(app_dir, str(out / "maya.log")):
        raise SystemExit("Maya did not start")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script")
    ap.add_argument("--targets")
    ap.add_argument("--out", default=str(HERE / "out"))
    ap.add_argument("--result", default="maya_ui.jsonl")
    ap.add_argument("--hang", type=float, default=120.0)
    ap.add_argument("--env", action="append", default=[], help="KEY=VALUE for the recorder (os.environ in Maya)")
    ap.add_argument("--app-dir", default=os.environ.get("UIREC_APP_DIR", str(HERE / "out" / "maya_app_dir")))
    ap.add_argument("--maya-env", action="append", default=[],
                    help="KEY=VALUE for Maya's launch environment (a running session keeps its own)")
    ap.add_argument("--quit", action="store_true")
    a = ap.parse_args()
    MAYA_ENV.update(dict(e.split("=", 1) for e in a.maya_env))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.quit:
        if maya_pids() and os.path.exists(PORT):
            send("import maya_session_boot; maya_session_boot.close()", 20)
            time.sleep(5)
        kill_maya()
        return
    Path(a.app_dir).mkdir(parents=True, exist_ok=True)
    res = out / a.result
    script = str(Path(a.script).resolve())
    env = {"UIREC_OUT": str(out), "UIREC_TARGETS": str(Path(a.targets).resolve()), "UIREC_DIR": str(HERE),
           "UIREC_NO_AUTORUN": "1", "UIREC_NO_QUIT": "1", **dict(e.split("=", 1) for e in a.env)}
    load = ("import os, json\nos.environ.update(%r)\n_UIREST = {'__name__': 'uirest_recorder'}\n"
            "exec(compile(open(%r).read(), %r, 'exec'), _UIREST)\n_UIREST['prepare']()\n") % (env, script, script)
    prepared = False
    while True:
        ensure(a.app_dir, out, "start" if not prepared else "restart")
        if not prepared:
            if send(load, 900) is None:
                raise SystemExit("recorder prepare() got no answer")
            prepared = True
        # next_target() writes the next pending target to UIREC_OUT/next.json (null when every target is done)
        if send("_UIREST['next_target']()", 60) is None:
            raise SystemExit("next_target() got no answer")
        nxt = json.loads((out / "next.json").read_text())
        if nxt is None:
            break
        t0 = time.time()
        r = send("_UIREST['one'](%r)" % json.dumps(nxt), a.hang)
        if r is None or not maya_pids():
            status = "maya exited" if not maya_pids() else "modal / hang"
            with open(res, "a") as f:
                f.write(json.dumps({**nxt, "status": status,
                                    "note": "no answer for %ds" % (time.time() - t0) if status != "maya exited"
                                    else "Maya quit or crashed on this item", "date": time.strftime("%Y-%m-%d %H:%M")})
                        + "\n")
            with open(out / "session.log", "a") as f:
                f.write("%s %s: %s\n" % (time.strftime("%H:%M:%S"), status, nxt))
            kill_maya()
            prepared = False
    print("done:", res)


if __name__ == "__main__":
    main()
