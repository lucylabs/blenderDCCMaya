"""GUI Maya probe (tag alayer): animation-layer bake / merge workflow. Dumps the Merge Layers and Bake Simulation
option windows (every Qt control: kind, text, checked / value, enabled) with screenshots, records every modal
dialog Maya shows while merging / baking layered objects (text, buttons, screenshot, the button pressed) and the
resulting curves. Behaviour only (public cmds / MEL runtime commands, Qt widgets on screen).

Launched by run_maya_ui.py --script parity/ui/alayer_gui_probe.py --out parity/ui/out/alayer (scratch MAYA_APP_DIR).
Plans: ALAYER_PLAN env var = path of a JSON list of step names (default: all)."""

import json
import os
import traceback

import maya.cmds as cmds
import maya.mel as mel

OUT = os.environ["UIREC_OUT"]
SHOTS = os.path.join(OUT, "shots")
os.makedirs(SHOTS, exist_ok=True)
RES = {}
ANSWERS = []          # button texts to press on the next modal dialogs (FIFO); empty -> first button
DIALOGS = []

try:
    from PySide6 import QtCore, QtWidgets
except ImportError:                    # pragma: no cover
    from PySide2 import QtCore, QtWidgets


def progress(step):
    with open(os.path.join(OUT, "progress.txt"), "w") as f:
        f.write("%s\tstep\n" % step)


def widget_dump(w):
    out = []
    for c in w.findChildren(QtWidgets.QWidget):
        if not c.isVisible():
            continue
        kind = type(c).__name__
        d = None
        if isinstance(c, QtWidgets.QLabel) and c.text().strip():
            d = {"k": "label", "text": c.text()}
        elif isinstance(c, QtWidgets.QRadioButton):
            d = {"k": "radio", "text": c.text(), "on": c.isChecked()}
        elif isinstance(c, QtWidgets.QCheckBox):
            d = {"k": "check", "text": c.text(), "on": c.isChecked()}
        elif isinstance(c, QtWidgets.QLineEdit):
            d = {"k": "field", "text": c.text()}
        elif isinstance(c, QtWidgets.QComboBox):
            d = {"k": "combo", "items": [c.itemText(i) for i in range(c.count())], "cur": c.currentText()}
        elif isinstance(c, QtWidgets.QPushButton) and c.text().strip():
            d = {"k": "button", "text": c.text()}
        elif isinstance(c, QtWidgets.QAbstractSlider):
            d = {"k": "slider", "value": c.value()}
        if d is None:
            continue
        g = c.mapTo(w, QtCore.QPoint(0, 0))
        d.update({"enabled": c.isEnabled(), "x": g.x(), "y": g.y(), "cls": kind})
        out.append(d)
    out.sort(key=lambda d: (d["y"], d["x"]))
    return out


def grab(w, name):
    QtWidgets.QApplication.processEvents()
    path = os.path.join(SHOTS, name + ".png")
    try:
        w.grab().save(path)
    except Exception:
        path = None
    return path


def _poll():
    w = QtWidgets.QApplication.activeModalWidget()
    if w is None or getattr(w, "_alayer_seen", False):
        return
    w._alayer_seen = True
    n = len(DIALOGS)
    rec = {"title": w.windowTitle(), "controls": widget_dump(w), "shot": grab(w, "dialog_%02d" % n),
           "step": RES.get("_step")}
    buttons = [b for b in w.findChildren(QtWidgets.QAbstractButton) if b.isVisible() and b.text().strip()]
    want = ANSWERS.pop(0) if ANSWERS else None
    pick = next((b for b in buttons if b.text().replace("&", "") == want), None) if want else None
    if pick is None and buttons:
        pick = buttons[-1] if want == "LAST" else buttons[0]
    rec["pressed"] = pick.text() if pick is not None else None
    DIALOGS.append(rec)
    if pick is not None:
        QtCore.QTimer.singleShot(200, pick.click)
    else:
        QtCore.QTimer.singleShot(200, w.close)


TIMER = QtCore.QTimer()
TIMER.timeout.connect(_poll)
TIMER.start(300)


def keys(node, at=None):
    q = dict(at=at) if at else {}
    tc = cmds.keyframe(node, q=True, tc=True, **q) or []
    vc = cmds.keyframe(node, q=True, vc=True, **q) or []
    itt = cmds.keyTangent(node, q=True, itt=True, **q) or []
    ott = cmds.keyTangent(node, q=True, ott=True, **q) or []
    ia = cmds.keyTangent(node, q=True, ia=True, **q) or []
    oa = cmds.keyTangent(node, q=True, oa=True, **q) or []
    return [[t, round(v, 5), i, o, round(a, 3), round(b, 3)] for t, v, i, o, a, b in zip(tc, vc, itt, ott, ia, oa)]


def scene_state(node="box"):
    st = {"layers": {}, "curves": {}}
    for L in cmds.ls(type="animLayer"):
        st["layers"][L] = {"attrs": cmds.animLayer(L, q=True, attribute=True),
                           "curves": cmds.animLayer(L, q=True, anc=True), "mute": cmds.animLayer(L, q=True, mute=True),
                           "override": cmds.animLayer(L, q=True, override=True),
                           "weight": cmds.animLayer(L, q=True, weight=True),
                           "parent": cmds.animLayer(L, q=True, parent=True),
                           "selected": cmds.animLayer(L, q=True, selected=True)}
    for cv in sorted(cmds.ls(type="animCurve")):
        st["curves"][cv] = keys(cv)
    if cmds.objExists(node):
        st["ty"] = [round(cmds.getAttr(node + ".ty", t=f), 5) for f in range(1, 21)]
        st["tx"] = [round(cmds.getAttr(node + ".tx", t=f), 5) for f in range(1, 21)]
    return st


def layered(override=False, second=False):
    cmds.file(new=True, force=True)
    cmds.playbackOptions(min=1, max=20, ast=1, aet=20)
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (10, 4), (20, 1)):
        cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
    cmds.setKeyframe(c, attribute="translateX", t=1, v=1)
    cmds.setKeyframe(c, attribute="translateX", t=20, v=3)
    cmds.select(c)
    lay = cmds.animLayer("layerA", addSelectedObjects=True, override=override)
    cmds.setKeyframe(c, attribute="translateY", t=5, v=3, animLayer=lay)
    cmds.setKeyframe(c, attribute="translateY", t=15, v=2, animLayer=lay)
    if second:
        lay2 = cmds.animLayer("layerB", addSelectedObjects=True)
        cmds.setKeyframe(c, attribute="translateX", t=8, v=2, animLayer=lay2)
        cmds.setKeyframe(c, attribute="translateY", t=12, v=5, animLayer=lay2)
    return c


def open_layer_editor():
    """Show the Channel Box / Layer Editor Anim tab so the layer editor exists."""
    for cmd in ('if (!`isChannelBoxVisible`) ToggleChannelsLayers;', 'ChannelBoxLayerEditor',
                'setChannelBoxLayerEditorTab "Anim"', 'layerEditorShowAnimationTab'):
        try:
            mel.eval(cmd)
        except Exception:
            pass
    QtWidgets.QApplication.processEvents()


def select_layers(names):
    for L in cmds.ls(type="animLayer"):
        try:
            cmds.animLayer(L, e=True, selected=L in names, preferred=L in names)
        except Exception:
            pass
    for L in names:
        try:
            mel.eval('animLayerEditorOnSelect "%s" 1;' % L)
        except Exception:
            pass
    QtWidgets.QApplication.processEvents()


def option_window(cmd, name):
    mel.eval(cmd)
    QtWidgets.QApplication.processEvents()
    win = None
    for w in QtWidgets.QApplication.topLevelWidgets():
        if w.isVisible() and "Options" in (w.windowTitle() or ""):
            win = w
    if win is None:
        return {"error": "no option window"}
    rec = {"title": win.windowTitle(), "controls": widget_dump(win), "shot": grab(win, name)}
    return rec


SET_OVS = []


def ov(**kw):
    for k, v in kw.items():
        SET_OVS.append(k)
        if isinstance(v, str):
            cmds.optionVar(sv=(k, v))
        elif isinstance(v, float):
            cmds.optionVar(fv=(k, v))
        else:
            cmds.optionVar(iv=(k, int(v)))


def step(name, fn):
    RES["_step"] = name
    progress(name)
    try:
        RES[name] = fn()
    except Exception:
        RES[name] = {"error": traceback.format_exc()[-1500:]}
    RES[name] = RES[name] if isinstance(RES[name], dict) else {"value": RES[name]}
    RES[name]["dialogs"] = [d for d in DIALOGS if d.get("step") == name]
    for k in SET_OVS:
        cmds.optionVar(remove=k)
    del SET_OVS[:]
    save()


def save():
    with open(os.path.join(OUT, "alayer_gui.json"), "w") as f:
        json.dump({k: v for k, v in RES.items() if not k.startswith("_")}, f, indent=1, default=str)


def close_option_box():
    try:
        mel.eval("hideOptionBox")
    except Exception:
        pass


# --- steps ---------------------------------------------------------------------------------------------------

def s_merge_window():
    layered()
    open_layer_editor()
    select_layers(["layerA"])
    r = option_window("performAnimLayerMerge 1", "merge_layers_options")
    r["optionVars"] = {k: cmds.optionVar(q=k) for k in cmds.optionVar(list=True) if k.startswith("animLayerMerge")}
    close_option_box()
    return r


def s_bake_window():
    layered()
    cmds.select("box")
    r = option_window("BakeSimulationOptions", "bake_simulation_options")
    r["optionVars"] = {k: cmds.optionVar(q=k) for k in cmds.optionVar(list=True)
                       if k.lower().startswith("bake") or "smart" in k.lower() or "sparse" in k.lower()}
    close_option_box()
    return r


def merge_case(layers_sel, answers=(), second=False, override=False, **opts):
    def run():
        layered(override=override, second=second)
        open_layer_editor()
        if opts:
            ov(**opts)
        select_layers(layers_sel)
        cmds.select(clear=True)
        ANSWERS[:] = list(answers)
        err = None
        try:
            mel.eval("performAnimLayerMerge 0")
        except Exception as ex:
            err = str(ex)[:500]
        st = scene_state()
        st["error"] = err
        st["opts"] = opts
        st["selected_layers"] = layers_sel
        return st
    return run


def bake_case(sel_layers=None, answers=(), second=False, select_obj=True, **opts):
    def run():
        layered(second=second)
        open_layer_editor()
        if sel_layers is not None:
            select_layers(sel_layers)
        if opts:
            ov(**opts)
        cmds.select("box" if select_obj else [], r=True)
        ANSWERS[:] = list(answers)
        err = None
        try:
            mel.eval("BakeSimulation")
        except Exception as ex:
            err = str(ex)[:500]
        st = scene_state()
        st["error"] = err
        st["opts"] = opts
        return st
    return run


def s_optionvars_after_bake_window():
    return {k: cmds.optionVar(q=k) for k in cmds.optionVar(list=True)}


def s_menu_dump():
    layered(second=True)
    open_layer_editor()
    out = []
    for m in cmds.lsUI(menus=True) or []:
        try:
            mel.eval('string $c = `menu -q -pmc "%s"`; if ($c != "") eval($c);' % m)
        except Exception:
            pass
        items = cmds.menu(m, q=True, itemArray=True) or []
        labels = []
        for it in items:
            try:
                labels.append([it, cmds.menuItem(it, q=True, label=True), cmds.menuItem(it, q=True, optionBox=True)])
            except Exception:
                pass
        txt = " ".join(str(l[1]) for l in labels)
        if "Merge Layers" in txt or "Extract" in txt and "Layer" in txt:
            out.append({"menu": m, "label": cmds.menu(m, q=True, label=True), "items": labels})
    return {"menus": out}


def s_layer_with_child():
    def run():
        layered(second=True)
        open_layer_editor()
        cmds.animLayer("layerB", e=True, parent="layerA")
        if INC:
            ov(animLayerMergeChilds=1)
        select_layers(["layerA"])
        cmds.select(clear=True)
        try:
            mel.eval("performAnimLayerMerge 0")
            err = None
        except Exception as ex:
            err = str(ex)[:400]
        st = scene_state()
        st["error"] = err
        return st
    return run


INC = False

STEPS = [
    ("merge_window", s_merge_window),
    ("bake_window", s_bake_window),
    ("all_optionvars", s_optionvars_after_bake_window),
    ("merge_default_A", merge_case(["layerA"])),
    ("merge_default_base_A", merge_case(["BaseAnimation", "layerA"])),
    ("merge_default_AB", merge_case(["layerA", "layerB"], second=True)),
    ("merge_default_base_AB", merge_case(["BaseAnimation", "layerA", "layerB"], second=True)),
    ("merge_none_selected", merge_case([], second=True)),
    ("merge_smart_base_A", merge_case(["BaseAnimation", "layerA"], animLayerMergeSmartBake=1)),
    ("merge_smart_fid_base_A", merge_case(["BaseAnimation", "layerA"], animLayerMergeSmartBake=1,
                                          animLayerMergeSmartFidelity=1, animLayerMergeSmartFidelityDelta=2.0)),
    ("merge_bottom_AB", merge_case(["layerA", "layerB"], second=True, animLayerMergeUp=0)),
    ("merge_keep_AB", merge_case(["layerA", "layerB"], second=True, animLayerMergeDeleteLayers=0)),
    ("merge_bakeall0_A", merge_case(["BaseAnimation", "layerA"], animLayerMergeBakeAll=0)),
    ("merge_sample2_A", merge_case(["BaseAnimation", "layerA"], animLayerMergeByTime=2.0)),
    ("merge_override_A", merge_case(["BaseAnimation", "layerA"], override=True)),
    ("bake_default_layered", bake_case()),
    ("bake_layer_selected", bake_case(sel_layers=["layerA"])),
    ("bake_two_layers_one_sel", bake_case(sel_layers=["layerA"], second=True)),
    ("bake_two_layers_one_sel_last", bake_case(sel_layers=["layerA"], second=True, answers=["LAST"])),
    ("menu_dump", s_menu_dump),
    ("bake_newlayer", bake_case(bakeSimulationBakeOnOverrideLayer=1)),
    ("bake_remove_attrs", bake_case(bakeSimulationRemoveBakedAttributeFromLayer=1)),
    ("bake_clear_anim", bake_case(bakeSimulationRemoveBakedAnimFromLayer=1)),
    ("bake_smart_layered", bake_case(bakeSimulationSmartBake=1)),
    ("bake_sparse_layered", bake_case(bakeSimulationSparseAnimCurve=1)),
    ("bake_newlayer_smart_two", bake_case(second=True, bakeSimulationBakeOnOverrideLayer=1, bakeSimulationSmartBake=1)),
    ("bake_remove_attrs_two_sel", bake_case(sel_layers=["layerA"], second=True,
                                            bakeSimulationRemoveBakedAttributeFromLayer=1)),
    ("merge_base_only", merge_case(["BaseAnimation"], second=True)),
    ("merge_result_additive_AB", merge_case(["layerA", "layerB"], second=True, animLayerMergeResultType=1)),
    ("merge_result_override_AB", merge_case(["layerA", "layerB"], second=True, animLayerMergeResultType=2)),
    ("merge_smart_AB", merge_case(["layerA", "layerB"], second=True, animLayerMergeSmartBake=1)),
    ("merge_override_AB_auto", merge_case(["layerA", "layerB"], second=True, override=True)),
    ("merge_child_selected", s_layer_with_child()),
]


def run_all():
    plan = None
    if os.environ.get("ALAYER_PLAN"):
        plan = json.load(open(os.environ["ALAYER_PLAN"]))
    for name, fn in STEPS:
        if plan is None or name in plan:
            step(name, fn)
    RES["version"] = cmds.about(version=True)
    save()
    with open(os.path.join(OUT, "progress.txt"), "w") as f:
        f.write("DONE\n")
    cmds.quit(force=True)


cmds.evalDeferred(run_all, lowestPriority=True)
