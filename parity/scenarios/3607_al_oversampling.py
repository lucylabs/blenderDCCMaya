"""bakeResults -oversamplingRate 2 (half-frame keys) and -oversamplingRate 2 -sampleBy 2 (whole frames) on a constrained cube."""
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

def constrained(name="box"):
    c = cmds.polyCube(n=name)[0]
    src = cmds.spaceLocator(n="loc")[0]
    for t, v in ((1, 0), (7, 4), (13, 1), (20, 3)):
        cmds.setKeyframe(src, attribute="translateY", t=t, v=v)
    cmds.setKeyframe(src, attribute="translateX", t=3, v=2)
    cmds.setKeyframe(src, attribute="translateX", t=9, v=2)
    cmds.pointConstraint(src, c)
    return c

c = constrained()
cmds.bakeResults(c, attribute=["ty"], t=(1, 10), simulation=True, oversamplingRate=2)
out_ty = keys_on("box.ty")
cmds.delete(c)
cmds.delete("loc")
c = constrained("box2")
cmds.bakeResults(c, attribute=["ty"], t=(1, 10), simulation=True, oversamplingRate=2, sampleBy=2)
out_ty2 = keys_on("box2.ty")
