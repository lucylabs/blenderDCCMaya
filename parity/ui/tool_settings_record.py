"""Run inside GUI Maya (public maya.cmds / MEL / PySide only), launched by run_maya_ui.py --script: for every target of
UIREC_TARGETS that starts a tool, run its menu command (option box included) with a polySphere selected and record
the tool context field by field:

- ``ctx``: the context name, its class / title (contextInfo) and the context command found for it;
- ``flags``: every flag of that context command (``help <cmd>``) queried on the context (``<cmd> -q -<flag> ctx``):
  the tool's settings and their factory values (scratch MAYA_APP_DIR);
- ``settings``: the Tool Settings window, every collapsed frame expanded first, as visible Qt widgets in layout order
  (maya_ui_record.qt_texts), plus the frame titles.

Writes UIREC_OUT/maya_tools.jsonl (resume: targets already in it are skipped) and UIREC_OUT/progress.txt.
"""

import json
import os
import re
import time
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = os.environ["UIREC_OUT"]
TARGETS = os.environ["UIREC_TARGETS"]
# exec'd by run_maya_ui.py (no __file__): maya_ui_record.py sits next to this script, in UIREC_DIR
REC = os.path.join(os.environ.get("UIREC_DIR") or os.path.dirname(TARGETS), "maya_ui_record.py")

# maya_ui_record's helpers (menu walk, Qt dump, idle) without its auto-run line
_src = open(REC).read().rsplit("cmds.evalDeferred(run", 1)[0]
_ns = {"__name__": "maya_ui_record_lib"}
exec(compile(_src, REC, "exec"), _ns)
collect, qt_texts, _idle, ctx_info, visible_wcs = (_ns["collect"], _ns["qt_texts"], _ns["_idle"], _ns["ctx_info"],
                                                    _ns["visible_wcs"])
_ns["MAX_CONTROLS"] = 2000

SKIP_FLAGS = {"edit", "query", "exists", "help", "history", "name", "image1", "image2", "image3", "toolName",
              "dragSlider", "outline"}
_CMD_CACHE = {}
# context class -> its context command where the name isn't the class + Ctx / Context (Maya command reference)
CTX_COMMANDS = {
    "manipMove": ["manipMoveContext"], "manipRotate": ["manipRotateContext"], "manipScale": ["manipScaleContext"],
    "artAttrSkin": ["artAttrSkinPaintCtx"], "artAttr": ["artAttrCtx"], "artAttrColorPerVertex": ["artAttrPaintVertexCtx"],
    "artAttrBlendShape": ["artAttrBlendShapeCtx"], "art3dPaint": ["art3dPaintCtx"], "artSetPaint": ["artSetPaintCtx"],
    "artSelect": ["artSelectCtx"], "artPuttyCtx": ["artPuttyCtx"], "dynWireCtx": ["dynWireCtx"],
    "jointContext": ["jointCtx"], "ikHandleContext": ["ikHandleCtx"], "ikSplineHandleContext": ["ikSplineHandleCtx"],
    "curveContextCV": ["curveCVCtx"], "curveContextEP": ["curveEPCtx"], "pencilContext": ["curveSketchCtx"],
    "createPolyFacetContext": ["polyCreateFacetCtx"], "polyAppendFacetContext": ["polyAppendFacetCtx"],
    "texWinToolCtx": ["texWinToolCtx"], "showManips": ["showManipCtx"], "trackCtx": ["trackCtx"],
    "dollyCtx": ["dollyCtx"], "softMod": ["softModCtx"], "snapTogetherCtx": ["snapTogetherCtx"],
    "wireContext": ["wireContext"], "arcContext3": ["threePointArcCtx"], "arcContext2": ["twoPointArcCtx"],
    "bezierContext": ["curveBezierCtx"], "superCtx": ["selectContext"], "dynParticleCtx": ["dynParticleCtx"],
    "artAttrTool": ["artAttrCtx"], "artUserPaint": ["artUserPaintCtx"], "artFluidAttr": ["artFluidAttrCtx"],
}


# a tool's super context wraps the context that holds its settings (Move Tool: moveSuperContext -> Move)
SUPER = {"moveSuperContext": "Move", "RotateSuperContext": "Rotate", "scaleSuperContext": "Scale"}


def ctx_command(ctx, cls):
    """(context command, context name) of ``ctx`` (class ``cls``): the command whose -q -image1 answers for the
    context (or for the context a super context wraps)."""
    names = [ctx, SUPER.get(ctx, ctx.replace("SuperContext", "Context"))]
    cands = ([_CMD_CACHE[cls]] if _CMD_CACHE.get(cls) else []) + [
        cls, cls + "Context", cls + "Ctx", cls[0].lower() + cls[1:] + "Ctx", cls.replace("Context", "Ctx")]
    # only names derived from the class: probing an unrelated context command on a context can crash Maya (a
    # modelingToolkit context command queried on the Move Tool's context did)
    cands += CTX_COMMANDS.get(cls, [])
    for n in cands:
        fn = getattr(cmds, n, None) if n else None
        if fn is None:
            continue
        for name in names:
            try:
                fn(name, q=True, image1=True)
            except Exception:
                continue
            _CMD_CACHE[cls] = n
            return n, name
    return None, None


def flags_of(cmd):
    try:
        txt = cmds.help(cmd)
    except Exception:
        return []
    out = []
    for ln in txt.splitlines():
        m = re.match(r"^\s*-(\w+)\s+-(\w+)\s*(.*)$", ln)
        if m:
            out.append((m.group(2), m.group(3).strip()))
    return out


def query_flags(cmd, ctx):
    fn = getattr(cmds, cmd)
    res = {}
    for flag, args in flags_of(cmd):
        if flag in SKIP_FLAGS:
            continue
        try:
            res[flag] = fn(ctx, q=True, **{flag: True})
        except Exception as ex:
            res[flag] = {"error": str(ex).strip().splitlines()[0][:120] if str(ex).strip() else "?",
                         "args": args}
    return res


def expand_frames(root):
    """Open every collapsed frame of the Tool Settings so all fields are visible; returns the frame titles."""
    titles = []
    for _ in range(3):
        for fl in cmds.lsUI(type="frameLayout", long=True) or []:
            if root not in fl:
                continue
            try:
                if cmds.frameLayout(fl, q=True, collapse=True):
                    cmds.frameLayout(fl, e=True, collapse=False)
                    cc = cmds.frameLayout(fl, q=True, expandCommand=True)
                    if cc:
                        try:
                            cc() if callable(cc) else mel.eval(cc)
                        except Exception:
                            pass
            except Exception:
                pass
        _idle(6)
    for fl in cmds.lsUI(type="frameLayout", long=True) or []:
        if root in fl:
            try:
                if cmds.frameLayout(fl, q=True, visible=True):
                    titles.append(cmds.frameLayout(fl, q=True, label=True))
            except Exception:
                pass
    return titles


def run_one(t, cmd):
    rec = {"path": t["path"], "kind": t["kind"], "command": _ns["_text"](cmd)}
    if cmds.window("OptionBoxWindow", exists=True):
        cmds.deleteUI("OptionBoxWindow")
    cmds.file(new=True, force=True)
    sph = cmds.polySphere(name="probeSphere")[0]
    cmds.select(sph)
    cmds.setToolTo("selectSuperContext")
    ctx0 = cmds.currentCtx()
    try:
        cmd() if callable(cmd) else mel.eval(cmd)
    except Exception as ex:
        rec["error"] = str(ex).strip()[:300]
    _idle(10)
    time.sleep(0.4)
    _idle(15)
    ctx = cmds.currentCtx()
    if ctx == ctx0:
        rec["status"] = "no tool"
        return rec
    info = ctx_info(ctx)
    rec["ctx"] = info
    c, name = ctx_command(ctx, info.get("class") or "")
    rec["ctx_command"], rec["ctx_name"] = c, name
    if c:
        rec["flags"] = query_flags(c, name)
    try:
        mel.eval("toolPropertyWindow -inMainWindow true")
    except Exception:
        pass
    _idle(15)
    if cmds.workspaceControl("ToolSettings", exists=True):
        rec["frames"] = expand_frames("ToolSettings")
        _idle(10)
        rec["settings"] = qt_texts("ToolSettings", False)
    rec["status"] = "tool"
    cmds.setToolTo("selectSuperContext")
    return rec


def main():
    res_path = os.path.join(OUT, "maya_tools.jsonl")
    done = set()
    if os.path.exists(res_path):
        for ln in open(res_path):
            try:
                r = json.loads(ln)
                done.add((r["path"], r["kind"]))
            except ValueError:
                pass
    targets = [t for t in json.load(open(TARGETS)) if (t["path"], t["kind"]) not in done]
    cmds.menuSet(currentMenuSet="modelingMenuSet")
    cmds_by = collect()
    mel.eval('setMenuMode("modelingMenuSet")')
    _idle()
    for t in targets:
        with open(os.path.join(OUT, "progress.txt"), "w") as f:
            f.write("%s\t%s\t%f\n" % (t["path"], t["kind"], time.time()))
        key = (t["path"], t["kind"])
        if key not in cmds_by:
            rec = {"path": t["path"], "kind": t["kind"], "status": "not in menus"}
        else:
            try:
                rec = run_one(t, cmds_by[key])
            except Exception:
                rec = {"path": t["path"], "kind": t["kind"], "status": "recorder error",
                       "error": traceback.format_exc()[-600:]}
        rec["date"] = time.strftime("%Y-%m-%d %H:%M")
        with open(res_path, "a") as f:
            f.write(json.dumps(rec, default=str) + "\n")
    with open(os.path.join(OUT, "progress.txt"), "w") as f:
        f.write("DONE\n")


# --- the persistent-session API (run_maya_session.py) ----------------------------------------------------------

_S = {}


def prepare():
    res_path = os.path.join(OUT, "maya_tools.jsonl")
    done = set()
    if os.path.exists(res_path):
        for ln in open(res_path):
            try:
                r = json.loads(ln)
                done.add((r["path"], r["kind"]))
            except ValueError:
                pass
    cmds.menuSet(currentMenuSet="modelingMenuSet")
    cmds_by = collect()
    mel.eval('setMenuMode("modelingMenuSet")')
    _idle()
    _S.update(res=res_path, cmds_by=cmds_by,
              queue=[t for t in json.load(open(TARGETS)) if (t["path"], t["kind"]) not in done])


def next_target():
    with open(os.path.join(OUT, "next.json"), "w") as f:
        json.dump({"path": _S["queue"][0]["path"], "kind": _S["queue"][0]["kind"]} if _S["queue"] else None, f)


def one(tjson):
    t = json.loads(tjson)
    if not any((q["path"], q["kind"]) == (t["path"], t["kind"]) for q in _S["queue"]):
        return        # the command port may hand the same code over twice: run each target once
    _S["queue"] = [q for q in _S["queue"] if (q["path"], q["kind"]) != (t["path"], t["kind"])]
    key = (t["path"], t["kind"])
    if key not in _S["cmds_by"]:
        rec = {"path": t["path"], "kind": t["kind"], "status": "not in menus"}
    else:
        try:
            rec = run_one(t, _S["cmds_by"][key])
        except Exception:
            rec = {"path": t["path"], "kind": t["kind"], "status": "recorder error",
                   "error": traceback.format_exc()[-600:]}
    rec["date"] = time.strftime("%Y-%m-%d %H:%M")
    with open(_S["res"], "a") as f:
        f.write(json.dumps(rec, default=str) + "\n")


def run():
    try:
        main()
    except Exception:
        with open(os.path.join(OUT, "error.txt"), "w") as f:
            f.write(traceback.format_exc())
    if os.environ.get("UIREC_NO_QUIT") != "1":
        cmds.quit(force=True)


if os.environ.get("UIREC_NO_AUTORUN") != "1":
    cmds.evalDeferred(run, lowestPriority=True)
