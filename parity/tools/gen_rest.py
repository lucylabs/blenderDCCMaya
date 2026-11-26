import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
S = {}
def add(name, doc, parity, body, head="import maya.cmds as cmds\n"):
    S[name] = '"""%s"""\nPARITY = %s\n\n%s\n%s' % (doc, parity, head, body.strip() + "\n")

# ---- audio
AH = """import os

import maya.cmds as cmds

WAV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b7_tone_2s.wav")
"""
AP = '{"issues": [], "tol": {"out": 1e-4}}'
Q = """
out_type = cmds.nodeType(s)
out_file = os.path.basename(cmds.getAttr(s + ".filename"))
out_offset = cmds.sound(s, q=True, offset=True)
out_length = cmds.sound(s, q=True, length=True)
out_end = cmds.sound(s, q=True, endTime=True)
out_src = [cmds.sound(s, q=True, sourceStart=True), cmds.sound(s, q=True, sourceEnd=True)]
"""
add("776_au_sound_file", "Audio > Import Audio: sound -file on a 2 s mono .wav: node type, file, offset, length (48 frames at film), end time.",
    AP, "s = cmds.sound(file=WAV)\nout_name = s\n" + Q, AH)
add("777_au_sound_offset", "sound -file -offset 10: the clip starts at frame 10, end time 58.",
    AP, "s = cmds.sound(file=WAV, offset=10)\n" + Q, AH)
add("778_au_sound_name_edit", "sound -name dialog, then sound -e -offset 5 -sourceStart 12 -sourceEnd 36: the trimmed clip's queries.",
    AP, """s = cmds.sound(file=WAV, name="dialog")
out_name = s
cmds.sound(s, e=True, offset=5, sourceStart=12, sourceEnd=36)
""" + Q, AH)
add("779_au_sound_setattr", "setAttr on the audio node (offset 20, sourceStart 6, sourceEnd 30): sound -q reads the attributes back.",
    AP, """s = cmds.sound(file=WAV)
cmds.setAttr(s + ".offset", 20)
cmds.setAttr(s + ".sourceStart", 6)
cmds.setAttr(s + ".sourceEnd", 30)
out_attrs = [cmds.getAttr(s + "." + a) for a in ("offset", "sourceStart", "sourceEnd")]
""" + Q, AH)
add("780_au_sound_ntsc", "currentUnit -time ntsc, then sound -file: the 2 s clip is 60 frames long.",
    AP, """cmds.currentUnit(time="ntsc")
s = cmds.sound(file=WAV, offset=1)
""" + Q, AH)
add("781_au_sound_two_delete", "Two sounds, delete the first: ls -type audio lists the rest.",
    AP, """a = cmds.sound(file=WAV, name="first")
b = cmds.sound(file=WAV, name="second", offset=50)
out_before = sorted(cmds.ls(type="audio"))
cmds.delete(a)
out_after = sorted(cmds.ls(type="audio"))
""", AH)

# ---- rendering
LL = """
a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
lt = cmds.listRelatives(cmds.pointLight(n="key"), parent=True)[0]


def lit(light, **kw):
    return sorted(cmds.lightlink(q=True, light=light, shapes=False, transforms=True, sets=False, **kw) or [])
"""
RP = '{"issues": [101, 123], "tol": {}, "skip": ["uvs"]}'
add("782_rl_lightlink_default", "Light linking: a new point light lights every object (lightlink -q -light, transforms only).",
    RP, LL + """
out_lit = lit(lt)
out_lights_a = sorted(cmds.lightlink(q=True, object=a, shapes=False, transforms=True, sets=False) or [])
""")
add("783_rl_lightlink_break", "Lighting/Shading > Break Light Links (lightlink -b) on boxA: the light lights ballB only, boxA has no light.",
    RP, LL + """
cmds.lightlink(b=True, light=lt, object=a)
out_lit = lit(lt)
out_lights_a = sorted(cmds.lightlink(q=True, object=a, shapes=False, transforms=True, sets=False) or [])
""")
add("784_rl_lightlink_make", "Break then Make Light Links (lightlink -make) on boxA: both lit again.",
    RP, LL + """
cmds.lightlink(b=True, light=lt, object=a)
cmds.lightlink(make=True, light=lt, object=a)
out_lit = lit(lt)
""")
add("785_rl_lightlink_two_lights", "Two lights, break key -> boxA only: boxA lit by fill only, ballB by both.",
    RP, LL + """
fill = cmds.listRelatives(cmds.directionalLight(n="fill"), parent=True)[0]
cmds.lightlink(b=True, light=lt, object=a)
out_lights_a = sorted(cmds.lightlink(q=True, object=a, shapes=False, transforms=True, sets=False) or [])
out_lights_b = sorted(cmds.lightlink(q=True, object=b, shapes=False, transforms=True, sets=False) or [])
out_lit_fill = lit(fill)
""")
add("786_rl_shadowlink_break", "Break Shadow Links (lightlink -b -shadow) on ballB: shadow query lists boxA only; light links unchanged.",
    RP, LL + """
cmds.lightlink(b=True, light=lt, object=b, shadow=True)
out_shadow = lit(lt, shadow=True)
out_lit = lit(lt)
""")
RL = """
a = cmds.polyCube(n="boxA")[0]
b = cmds.polySphere(n="ballB")[0]
"""
add("787_rl_renderlayer_create", "Legacy render layer: createRenderLayer boxA -name bg -noRecurse: layers and members.",
    RP, RL + """
out_layer = cmds.createRenderLayer(a, name="bg", noRecurse=True)
out_layers = sorted(cmds.ls(type="renderLayer"))
out_members = sorted(cmds.editRenderLayerMembers("bg", q=True) or [])
""")
add("788_rl_renderlayer_members", "editRenderLayerMembers: add ballB, remove boxA from layer bg; members queried after each.",
    RP, RL + """
cmds.createRenderLayer(a, name="bg", noRecurse=True)
cmds.editRenderLayerMembers("bg", b, noRecurse=True)
out_added = sorted(cmds.editRenderLayerMembers("bg", q=True) or [])
cmds.editRenderLayerMembers("bg", a, remove=True)
out_removed = sorted(cmds.editRenderLayerMembers("bg", q=True) or [])
""")
add("789_rl_renderlayer_current", "editRenderLayerGlobals -currentRenderLayer bg and back: current layer queried.",
    RP, RL + """
cmds.createRenderLayer(a, name="bg", noRecurse=True)
cmds.editRenderLayerGlobals(currentRenderLayer="bg")
out_current = cmds.editRenderLayerGlobals(q=True, currentRenderLayer=True)
cmds.editRenderLayerGlobals(currentRenderLayer="defaultRenderLayer")
out_back = cmds.editRenderLayerGlobals(q=True, currentRenderLayer=True)
""")
add("790_rl_rendersetup_override", "Render Setup (Python API): layer 'beauty', collection 'balls' (pattern ball*), visibility override 0 on it, switch to the layer: members and visibility.",
    RP, RL + """
import maya.app.renderSetup.model.renderSetup as renderSetup

rs = renderSetup.instance()
lay = rs.createRenderLayer("beauty")
col = lay.createCollection("balls")
col.getSelector().setPattern("ball*")
ov = col.createAbsoluteOverride(b + "Shape", "visibility")
ov.setAttrValue(0)
rs.switchToLayer(lay)
out_members = sorted(col.getSelector().names())
out_vis = [cmds.getAttr(b + "Shape.visibility"), cmds.getAttr(a + "Shape.visibility")]
rs.switchToLayer(rs.getDefaultRenderLayer())
out_vis_default = cmds.getAttr(b + "Shape.visibility")
""")

# ---- skin layers
SK = """import json

import maya.cmds as cmds
import maya.mel as mel
"""
SB = """
m = cmds.polyCylinder(h=4, sx=4, sy=2, n="tube")[0]
cmds.select(clear=True)
j1 = cmds.joint(p=(0, -2, 0), n="j1")
j2 = cmds.joint(p=(0, 0, 0), n="j2")
j3 = cmds.joint(p=(0, 2, 0), n="j3")
sc = cmds.skinCluster([j1, j2, j3], m, toSelectedBones=True, n="skin")[0]
nv = cmds.polyEvaluate(m, v=True)
out_before = [cmds.skinPercent(sc, "%s.vtx[%d]" % (m, i), q=True, v=True) for i in range(nv)]
cmds.select(m)
mel.eval("InitializeSkinLayers")


def layers():
    return [(d["name"], d["enabled"], round(d["opacity"], 4), d["index"])
            for d in json.loads(cmds.ngst2Layers(sc, q=True, listLayers=True))]


def layer_weights(layer_id):
    return [cmds.ngst2Layers(sc, q=True, vertexInfluenceWeights=True, layerId=layer_id, vertexId=i) for i in range(nv)]
"""
KP = '{"issues": [106, 164], "tol": {"out": 1e-4}, "skip": ["uvs"], "dump": ["skin"]}'
add("791_sl_initialize", "Skin > Initialize Skin Layers on a 3-joint skinned cylinder: one base layer holding the skin's weights; skin weights unchanged.",
    KP, SB + """
out_layers = layers()
out_base = layer_weights(1)
out_after = [cmds.skinPercent(sc, "%s.vtx[%d]" % (m, i), q=True, v=True) for i in range(nv)]
out_data = cmds.ls(type="ngst2SkinLayerData")
""", SK)
add("792_sl_add_layer", "Skin layers: add an empty layer L2 on top (ngst2Layers -addLayer): layer list, current layer, its weights empty, skin unchanged.",
    KP, SB + """
out_new = cmds.ngst2Layers(sc, addLayer=True, name="L2")
out_layers = layers()
out_current = cmds.ngst2Layers(sc, q=True, currentLayer=True)
out_after = [cmds.skinPercent(sc, "%s.vtx[%d]" % (m, i), q=True, v=True) for i in range(nv)]
""", SK)
add("793_sl_layer_opacity_enabled", "Skin layers: base layer opacity 0.5, second layer disabled: listLayers reads them back; skin weights unchanged.",
    KP, SB + """
l2 = cmds.ngst2Layers(sc, addLayer=True, name="L2")
cmds.ngst2Layers(sc, e=True, layerId=1, opacity=0.5)
cmds.ngst2Layers(sc, e=True, layerId=l2, enabled=False)
out_layers = layers()
out_after = [cmds.skinPercent(sc, "%s.vtx[%d]" % (m, i), q=True, v=True) for i in range(nv)]
""", SK)

for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
