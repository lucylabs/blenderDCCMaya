"""Merge Layers with Oversampling Rate 2: half-frame keys (Maya's tangent angles at half frames differ from ours by < 0.01 deg, values match)."""
PARITY = {"tol": {"out": 0.02}, "skip": ["uvs"], "gui": "performAnimLayerMerge needs the Layer Editor: golden recorded in GUI Maya (gui_record.py)"}

import maya.cmds as cmds
import maya.mel as mel

def keys_on(plug, layer=None):
    """[times, values, in types, out types, in angles, out angles] of the plug's curve (on ``layer``)."""
    src = plug
    if layer is not None:
        cv = cmds.animLayer(layer, q=True, findCurveForPlug=plug)
        if not cv:
            return None
        src = cv[0]
    t = cmds.keyframe(src, q=True, tc=True) or []
    if not t:
        return None
    v = cmds.keyframe(src, q=True, vc=True) or []
    return [t, [round(x, 4) for x in v], cmds.keyTangent(src, q=True, itt=True) or [],
            cmds.keyTangent(src, q=True, ott=True) or [],
            [round(x, 2) for x in cmds.keyTangent(src, q=True, ia=True) or []],
            [round(x, 2) for x in cmds.keyTangent(src, q=True, oa=True) or []]]


def samples(plug, lo=1, hi=20):
    return [round(cmds.getAttr(plug, t=f), 4) for f in range(lo, hi + 1)]


def layer_list():
    root = cmds.animLayer(q=True, r=True)
    if not root:
        return []
    kids = cmds.animLayer(root, q=True, c=True) or []
    return [root] + [[k, bool(cmds.animLayer(k, q=True, mute=True)), bool(cmds.animLayer(k, q=True, override=True))]
                     for k in kids]

def layered(override=False, second=False):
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
    cmds.select(clear=True)
    return c

def merge(selected, **opts):
    root = cmds.animLayer(q=True, r=True)
    for L in [root] + (cmds.animLayer(root, q=True, c=True) or []):
        cmds.animLayer(L, e=True, selected=L in selected, preferred=L in selected)
    for L in selected:
        mel.eval('animLayerEditorOnSelect "%s" 1;' % L)      # the Layer Editor's own selection callback
    try:
        import maya.utils
        maya.utils.processIdleEvents()       # GUI Maya: let the Layer Editor show the new layers first
    except ImportError:
        pass
    defaults = {"animLayerMergeUp": 1, "animLayerMergeChilds": 0, "animLayerMergeResultType": 0,
                "animLayerMergeDeleteLayers": 1, "animLayerMergeByTime": 1.0, "animLayerMergeOversamplingRate": 1,
                "animLayerMergeSmartBake": 0, "animLayerMergeSmartFidelity": 0,
                "animLayerMergeSmartFidelityDelta": 5.0}
    defaults.update(opts)
    for k, v in defaults.items():
        if isinstance(v, float):
            cmds.optionVar(fv=(k, v))
        else:
            cmds.optionVar(iv=(k, v))
    mel.eval("performAnimLayerMerge 0")

c = layered(override=False, second=False)
merge(['BaseAnimation', 'layerA'], animLayerMergeOversamplingRate=2)

out_layers = layer_list()
out_ty = samples("box.ty")
out_tx = samples("box.tx")
out_keys = {}
for L in [x if isinstance(x, str) else x[0] for x in out_layers] or [None]:
    for plug in ("box.ty", "box.tx"):
        out_keys["%s %s" % (L, plug)] = keys_on(plug, L) if L is not None else keys_on(plug)
if len(out_layers) <= 1:
    out_keys["direct box.ty"] = keys_on("box.ty")
    out_keys["direct box.tx"] = keys_on("box.tx")
