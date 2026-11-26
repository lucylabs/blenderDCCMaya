#!/usr/bin/env python3
"""Launch GUI Maya on display :0 with maya_ui_record.py (or another recorder) and watch it: when the current
target makes no progress for --stall seconds (a modal dialog), kill Maya, record the target as "modal / hang" and
start again after it. Maya runs with a scratch MAYA_APP_DIR (factory option values, the user's ~/maya untouched)
and with crash reporting / analytics off.

    python3 run_maya_ui.py                      # targets.json -> out/maya_ui.jsonl
    python3 run_maya_ui.py --targets t.json --out <dir>
"""

import argparse
import json
import os
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
NO_REPORTS = {"MAYA_DISABLE_CER": "1", "MAYA_DISABLE_CIP": "1", "MAYA_DISABLE_ADP": "1", "MAYA_DISABLE_CLIC_IPM": "1"}


def kill_maya():
    out = subprocess.run(["pgrep", "-f", "^/usr/autodesk/maya2027/bin/maya.bin"], capture_output=True, text=True).stdout
    for p in out.split():
        try:
            os.kill(int(p), 9)
        except OSError:
            pass


def launch(script, env):
    cmd = 'python("exec(open(\\"%s\\").read())")' % script
    return subprocess.Popen(["maya", "-command", cmd], env=env, stdout=open(env["UIREC_OUT"] + "/maya.log", "a"),
                            stderr=subprocess.STDOUT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--targets", default=str(HERE / "targets.json"))
    ap.add_argument("--out", default=str(HERE / "out"))
    ap.add_argument("--script", default=str(HERE / "maya_ui_record.py"))
    ap.add_argument("--stall", type=float, default=45.0)
    ap.add_argument("--result", default="maya_ui.jsonl",
                    help="the recorder's JSONL in --out (hangs / exits are appended there so it resumes after them)")
    ap.add_argument("--start-timeout", type=float, default=240.0)
    ap.add_argument("--app-dir", default=os.environ.get("UIREC_APP_DIR", str(HERE / "out" / "maya_app_dir")))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    Path(a.app_dir).mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, DISPLAY=":0", __GLX_VENDOR_LIBRARY_NAME="nvidia", TMPDIR="/tmp",
               MAYA_APP_DIR=a.app_dir, UIREC_OUT=str(out), UIREC_TARGETS=a.targets, **NO_REPORTS)
    prog = out / "progress.txt"
    res = out / a.result
    for attempt in range(60):
        if prog.exists() and prog.read_text().startswith("DONE"):
            break
        if prog.exists():
            prog.unlink()
        kill_maya()
        p = launch(a.script, env)
        t0, last, last_t = time.time(), None, time.time()
        hung = None
        while p.poll() is None:
            time.sleep(2)
            cur = prog.read_text() if prog.exists() else None
            if cur and cur.startswith("DONE"):
                continue
            if cur != last:
                last, last_t = cur, time.time()
            if cur is None and time.time() - t0 > a.start_timeout:
                hung = "start"
                break
            if cur is not None and time.time() - last_t > a.stall:
                hung = cur
                break
        if hung:
            kill_maya()
            p.wait()
            if hung != "start":
                path, kind = hung.split("\t")[:2]
                with open(res, "a") as f:
                    f.write(json.dumps({"path": path, "kind": kind, "status": "modal / hang",
                                        "note": "no progress for %ds (modal dialog or blocking command)" % a.stall,
                                        "date": time.strftime("%Y-%m-%d %H:%M")}) + "\n")
                print("hang:", path, kind, flush=True)
            else:
                print("start timeout", flush=True)
        else:
            cur = prog.read_text() if prog.exists() else ""
            if cur and not cur.startswith("DONE"):
                path, kind = cur.split("\t")[:2]
                with open(res, "a") as f:
                    f.write(json.dumps({"path": path, "kind": kind, "status": "maya exited",
                                        "note": "Maya quit or crashed on this item (exit %s)" % p.returncode,
                                        "date": time.strftime("%Y-%m-%d %H:%M")}) + "\n")
            print("maya exited", p.returncode, cur.strip()[:80], flush=True)
    kill_maya()


if __name__ == "__main__":
    main()
