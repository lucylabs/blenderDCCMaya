"""bakeResults -sparseAnimCurveBake on curves driven by their own keys: full range, cut range (Auto end keys added), cut range with -preserveOutsideKeys (curve untouched)."""
PARITY = {"tol": {"out": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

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

def direct(name, tt="auto", step=False):
    c = cmds.polyCube(n=name)[0]
    for t, v in ((1, 0), (7, 4), (13, 1), (20, 3)):
        cmds.setKeyframe(c, attribute="translateY", t=t, v=v, itt=tt if tt != "step" else "linear",
                         ott=tt if tt != "step" else "linear")
    if tt == "step":
        cmds.keyTangent(c, at="ty", ott="step")
    cmds.setKeyframe(c, attribute="translateX", t=3, v=2)
    cmds.setKeyframe(c, attribute="translateX", t=9, v=2)
    return c

out = {}
for tt in ("auto", "linear", "spline", "step"):
    for tag, kw in (("full", dict(t=(1, 20))), ("cut", dict(t=(3, 15))),
                    ("cut_pok", dict(t=(3, 15), preserveOutsideKeys=True))):
        c = direct("c_%s_%s" % (tt, tag), tt)
        cmds.bakeResults(c, attribute=["ty", "tx"], simulation=True, sparseAnimCurveBake=True, **kw)
        out["%s %s ty" % (tt, tag)] = keys_on(c + ".ty")
        out["%s %s tx" % (tt, tag)] = keys_on(c + ".tx")
out_keys = out
