"""Generate parity scenarios 3600-3649 (tag alayer): bakeResults Smart Bake / Sparse Curve Bake / oversampling /
animation-layer destinations (mayapy goldens) and Animation Layer Editor Merge Layers (performAnimLayerMerge with
Maya's animLayerMerge* option variables; GUI Maya goldens via gui_record.py: the merge procedure needs the UI)."""

import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "scenarios")

HELPERS = '''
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
'''

DIRECT = '''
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
'''

CON = '''
def constrained(name="box"):
    c = cmds.polyCube(n=name)[0]
    src = cmds.spaceLocator(n="loc")[0]
    for t, v in ((1, 0), (7, 4), (13, 1), (20, 3)):
        cmds.setKeyframe(src, attribute="translateY", t=t, v=v)
    cmds.setKeyframe(src, attribute="translateX", t=3, v=2)
    cmds.setKeyframe(src, attribute="translateX", t=9, v=2)
    cmds.pointConstraint(src, c)
    return c
'''

LAYERED = '''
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
'''

LAYER_OUT = '''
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
'''

MERGE_PRE = '''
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
'''


def scen(num, name, doc, body, header='{"tol": {"out": 1e-3}, "skip": ["uvs"]}', parts=(HELPERS,), mel=False):
    path = os.path.join(OUT, "%d_al_%s.py" % (num, name))
    src = '"""%s"""\nPARITY = %s\n\nimport maya.cmds as cmds\n' % (doc, header)
    if mel:
        src += "import maya.mel as mel\n"
    src += "".join(parts) + "\n" + body.strip() + "\n"
    with open(path, "w") as f:
        f.write(src)


def main():
    H = (HELPERS, DIRECT)
    scen(3600, "smart_direct_auto", "bakeResults -smart on a cube keyed by its own Auto curves (full range): the "
         "curves' key times plus the range ends, same values and tangents.", '''
c = direct("box")
cmds.bakeResults(c, attribute=["tx", "ty"], t=(1, 20), simulation=True, smart=True)
out_ty = keys_on("box.ty")
out_tx = keys_on("box.tx")''', parts=H)
    scen(3601, "smart_direct_types", "bakeResults -smart on curves with Linear / Spline / Clamped / Flat / Plateau "
         "/ Step tangents (full range): types kept.", '''
out = {}
for tt in ("linear", "spline", "clamped", "flat", "plateau", "step"):
    c = direct("c_" + tt, tt)
    cmds.bakeResults(c, attribute=["ty"], t=(1, 20), simulation=True, smart=True)
    out[tt] = keys_on(c + ".ty")
out_keys = out''', parts=H)
    scen(3602, "smart_direct_cut", "bakeResults -smart -t 3:15 on curves of every tangent type: end keys with an "
         "Auto outer side and a Fixed inner side, neighbour keys re-measured.", '''
out = {}
for tt in ("auto", "linear", "spline", "flat", "step"):
    c = direct("c_" + tt, tt)
    cmds.bakeResults(c, attribute=["ty"], t=(3, 15), simulation=True, smart=True)
    out[tt] = keys_on(c + ".ty")
out_keys = out''', parts=H)
    scen(3603, "sparse_direct", "bakeResults -sparseAnimCurveBake on curves driven by their own keys: full range, "
         "cut range (Auto end keys added), cut range with -preserveOutsideKeys (curve untouched).", '''
out = {}
for tt in ("auto", "linear", "spline", "step"):
    for tag, kw in (("full", dict(t=(1, 20))), ("cut", dict(t=(3, 15))),
                    ("cut_pok", dict(t=(3, 15), preserveOutsideKeys=True))):
        c = direct("c_%s_%s" % (tt, tag), tt)
        cmds.bakeResults(c, attribute=["ty", "tx"], simulation=True, sparseAnimCurveBake=True, **kw)
        out["%s %s ty" % (tt, tag)] = keys_on(c + ".ty")
        out["%s %s tx" % (tt, tag)] = keys_on(c + ".tx")
out_keys = out''', parts=H)
    scen(3604, "smart_constraint", "bakeResults -smart on a point-constrained cube: keys at every key time of the "
         "target's curves (all channels) with Auto tangents.", '''
c = constrained()
cmds.bakeResults(c, attribute=["tx", "ty"], t=(1, 20), simulation=True, smart=True)
out_ty = keys_on("box.ty")
out_tx = keys_on("box.tx")''', parts=(HELPERS, CON))
    scen(3605, "smart_fidelity_constraint", "bakeResults -smart true 2 (Increase Fidelity, 2 %) on a "
         "point-constrained cube: fidelity keys added where the smart curve strays.", '''
c = constrained()
cmds.bakeResults(c, attribute=["ty"], t=(1, 20), simulation=True, smart=(True, 2))
out_ty = keys_on("box.ty")''', parts=(HELPERS, CON))
    scen(3606, "sparse_constraint", "bakeResults -sparseAnimCurveBake on a constrained cube: not a direct curve, "
         "so every sample is keyed.", '''
c = constrained()
cmds.bakeResults(c, attribute=["ty"], t=(1, 20), simulation=True, sparseAnimCurveBake=True)
out_ty = keys_on("box.ty")''', parts=(HELPERS, CON))
    scen(3607, "oversampling", "bakeResults -oversamplingRate 2 (half-frame keys) and -oversamplingRate 2 "
         "-sampleBy 2 (whole frames) on a constrained cube.", '''
c = constrained()
cmds.bakeResults(c, attribute=["ty"], t=(1, 10), simulation=True, oversamplingRate=2)
out_ty = keys_on("box.ty")
cmds.delete(c)
cmds.delete("loc")
c = constrained("box2")
cmds.bakeResults(c, attribute=["ty"], t=(1, 10), simulation=True, oversamplingRate=2, sampleBy=2)
out_ty2 = keys_on("box2.ty")''', parts=(HELPERS, CON))
    LH = (HELPERS, LAYERED)
    for num, name, doc, flags in (
            (3608, "bake_layered_plain", "bakeResults on an object in an additive layer: BaseAnimation gets the "
             "layered result, the layer stays (Maya then adds it again).", ""),
            (3609, "bake_layered_new_layer", "bakeResults -bakeOnOverrideLayer (Bake To: New Layer): an Override layer "
             "BakeResults with the baked attributes.", ", bakeOnOverrideLayer=True"),
            (3610, "bake_layered_remove_attrs", "bakeResults -removeBakedAttributeFromLayer (Baked layers: Remove "
             "Attributes).", ", removeBakedAttributeFromLayer=True"),
            (3611, "bake_layered_clear_anim", "bakeResults -removeBakedAnimFromLayer (Baked layers: Clear Animation).",
             ", removeBakedAnimFromLayer=True"),
            (3612, "bake_layered_smart", "bakeResults -smart on a layered object: keys at the base and layer key "
             "times.", ", smart=True"),
            (3613, "bake_layered_sparse", "bakeResults -sparseAnimCurveBake on a layered object: not a direct curve, "
             "every sample keyed.", ", sparseAnimCurveBake=True"),
            (3614, "bake_layered_resolve", "bakeResults -destinationLayer BaseAnimation -resolveWithoutLayer layerA "
             "(merge layerA into BaseAnimation).", ', destinationLayer="BaseAnimation", resolveWithoutLayer=["layerA"]'),
            (3615, "bake_layered_two_new_layer_smart", "bakeResults -bakeOnOverrideLayer -smart with two additive "
             "layers.", ", bakeOnOverrideLayer=True, smart=True")):
        second = "two" in name
        hdr = '{"tol": {"out": 1e-3}, "skip": ["uvs"]}'
        if "new_layer" in name:
            hdr = ('{"tol": {"out": 1e-3}, "skip": ["uvs", "selection"], "accepted": "Maya leaves its '
                   'BakeResultsContainer (an asset container node holding the new layer) selected; the kit has no '
                   'container nodes, so nothing is selected"}')
        scen(num, name, doc, '''
c = layered(second=%s)
cmds.bakeResults(["box.tx", "box.ty"], t=(1, 20), simulation=True%s)
%s''' % (second, flags, LAYER_OUT), parts=LH, header=hdr)
    MH = (HELPERS, LAYERED, MERGE_PRE)
    for num, name, doc, sel, second, override, opts in (
            (3620, "merge_base_layer", "Merge Layers (default options) with BaseAnimation and layerA selected: "
             "BaseAnimation gets the result on every frame, layerA goes.", ["BaseAnimation", "layerA"], False, False, ""),
            (3621, "merge_two_layers", "Merge Layers with layerA and layerB selected: a new additive Merged_Layer over "
             "their key range.", ["layerA", "layerB"], True, False, ""),
            (3622, "merge_none_selected", "Merge Layers with no layer selected: every layer but BaseAnimation merges.",
             [], True, False, ""),
            (3623, "merge_keep_layers", "Merge Layers with Delete Baked Layers off: the merged layers stay, muted.",
             ["layerA", "layerB"], True, False, "animLayerMergeDeleteLayers=0"),
            (3624, "merge_sample_by2", "Merge Layers with Sample by 2: keys every other frame from the range start.",
             ["BaseAnimation", "layerA"], False, False, "animLayerMergeByTime=2.0"),
            (3625, "merge_result_override", "Merge Layers with Result Layer Mode Override: Merged_Layer holds the "
             "full result.", ["layerA", "layerB"], True, False, "animLayerMergeResultType=2"),
            (3626, "merge_smart_base", "Merge Layers with Smart Bake, BaseAnimation and layerA: keys at the base and "
             "layer key times.", ["BaseAnimation", "layerA"], False, False, "animLayerMergeSmartBake=1"),
            (3627, "merge_smart_two_layers", "Merge Layers with Smart Bake, layerA and layerB: each attribute keyed "
             "at its own curves' key times and the range ends.", ["layerA", "layerB"], True, False,
             "animLayerMergeSmartBake=1"),
            (3628, "merge_override_layer_base", "Merge Layers of an Override layer into BaseAnimation.",
             ["BaseAnimation", "layerA"], False, True, ""),
            (3629, "merge_base_only_selected", "Merge Layers with only BaseAnimation selected: it merges with the "
             "layer above it.", ["BaseAnimation"], True, False, ""),
            (3630, "merge_smart_fidelity", "Merge Layers with Smart Bake + Increase Fidelity 2 %.",
             ["BaseAnimation", "layerA"], False, False,
             "animLayerMergeSmartBake=1, animLayerMergeSmartFidelity=1, animLayerMergeSmartFidelityDelta=2.0"),
            (3631, "merge_oversampling2", "Merge Layers with Oversampling Rate 2: half-frame keys (Maya's tangent "
             "angles at half frames differ from ours by < 0.01 deg, values match).",
             ["BaseAnimation", "layerA"], False, False, "animLayerMergeOversamplingRate=2")):
        scen(num, name, doc, '''
c = layered(override=%s, second=%s)
merge(%r%s)
%s''' % (override, second, sel, (", " + opts) if opts else "", LAYER_OUT),
             header='{"tol": {"out": %s}, "skip": ["uvs"], "gui": "performAnimLayerMerge needs the Layer Editor: '
                    'golden recorded in GUI Maya (gui_record.py)"}' % ("0.02" if "oversampling" in name else "1e-3"),
             parts=MH, mel=True)


if __name__ == "__main__":
    main()
