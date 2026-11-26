import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
S = {}
def add(name, doc, parity, body, head="import maya.cmds as cmds\n"):
    S[name] = '"""%s"""\nPARITY = %s\n\n%s\n%s' % (doc, parity, head, body.strip() + "\n")
KP = '{"issues": [467], "tol": {"out": 1e-4}, "skip": ["uvs"]}'
FIVE = """
c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
"""
TWO = """
a = cmds.polyCube(n="src")[0]
b = cmds.polyCube(n="dst")[0]
for t, v in ((1, 0), (5, 4), (10, 2)):
    cmds.setKeyframe(a, attribute="translateY", t=t, v=v)
for t, v in ((1, 1), (8, 7), (20, 3)):
    cmds.setKeyframe(b, attribute="translateY", t=t, v=v)
cmds.copyKey(a, attribute="translateY", time=(1, 10))
"""
Q = """
out_times = cmds.keyframe(%s, attribute="%s", q=True, timeChange=True)
out_values = cmds.keyframe(%s, attribute="%s", q=True, valueChange=True)
"""
add("795_ek_cut_option_curve", "Edit > Keys > Cut Keys, time 5:10, option curve: the gap closes (later keys shift left 6 frames).",
    KP, FIVE + 'cmds.cutKey(c, attribute="translateX", time=(5, 10), option="curve")' + Q % ("c", "translateX", "c", "translateX"))
add("796_ek_cut_option_keys_paste", "Cut Keys 5:10 (option keys) then Paste Keys at 30 on the same channel: the clipboard lands at 30.",
    KP, FIVE + 'cmds.cutKey(c, attribute="translateX", time=(5, 10), option="keys")\ncmds.pasteKey(c, attribute="translateX", time=(30, 30))' + Q % ("c", "translateX", "c", "translateX"))
add("797_ek_paste_replace", "Copy Keys 1:10, Paste Keys at 5 with option replace (replaces dst keys inside the pasted range).",
    KP, TWO + 'cmds.pasteKey(b, attribute="translateY", time=(5, 5), option="replace")' + Q % ("b", "translateY", "b", "translateY"))
add("798_ek_paste_replace_completely", "Copy Keys 1:10, Paste Keys with option replaceCompletely: dst curve = the clipboard.",
    KP, TWO + 'cmds.pasteKey(b, attribute="translateY", option="replaceCompletely")' + Q % ("b", "translateY", "b", "translateY"))
add("799_ek_paste_merge_offsets", "Copy Keys 1:10, Paste Keys option merge with timeOffset 20 and valueOffset 10.",
    KP, TWO + 'cmds.pasteKey(b, attribute="translateY", option="merge", timeOffset=20, valueOffset=10)' + Q % ("b", "translateY", "b", "translateY"))
add("800_ek_paste_insert_copies", "Copy Keys 1:10, Paste Keys at 12 option insert, copies 2: two copies and later keys pushed.",
    KP, TWO + 'cmds.pasteKey(b, attribute="translateY", time=(12, 12), option="insert", copies=2)' + Q % ("b", "translateY", "b", "translateY"))
add("801_ek_delete_keys_range", "Edit > Keys > Delete Keys over 3:12 (cutKey -clear): keys 5 and 10 removed, clipboard untouched.",
    KP, FIVE + 'cmds.copyKey(c, attribute="translateX", time=(15, 20))\ncmds.cutKey(c, attribute="translateX", time=(3, 12), clear=True)\ncmds.pasteKey(c, attribute="translateX", time=(40, 40))' + Q % ("c", "translateX", "c", "translateX"))
add("802_ek_delete_keys_object", "Delete Keys on the object (cutKey -clear, no attribute): every channel's keys gone; values stay at the current time.",
    KP, """
c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=10)
cmds.setKeyframe(c, attribute="rotateZ", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateZ", t=10, v=45)
cmds.currentTime(5)
cmds.cutKey(c, clear=True)
out_curves = cmds.keyframe(c, q=True, name=True)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateZ")]
""")
BD = """
c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
cmds.setKeyframe(c, attribute="translateY", t=21, v=10)
cmds.setKeyframe(c, attribute="translateY", t=11, v=8, breakdown=True)
"""
add("803_ek_breakdown_follows_key", "Key > Set Breakdown at 11 between keys 1 and 21; move key 21 -> 41: the breakdown keeps its relative time (21).",
    '{"issues": [496], "tol": {"out": 1e-4}, "skip": ["uvs"]}', BD + """
cmds.keyframe(c, attribute="translateY", time=(21, 21), timeChange=41, absolute=True)
out_breakdown = cmds.keyframe(c, attribute="translateY", q=True, breakdown=True)
""" + Q % ("c", "translateY", "c", "translateY"))
add("804_ek_breakdown_convert", "keyframe -e -breakdown true on a normal key and false on the breakdown: breakdown list swaps.",
    '{"issues": [496], "tol": {"out": 1e-4}, "skip": ["uvs"]}', BD + """
cmds.setKeyframe(c, attribute="translateY", t=31, v=2)
cmds.keyframe(c, attribute="translateY", time=(21, 21), breakdown=True)
cmds.keyframe(c, attribute="translateY", time=(11, 11), breakdown=False)
out_breakdown = cmds.keyframe(c, attribute="translateY", q=True, breakdown=True)
""")
add("805_ek_hold_current_keys", "Key > Hold Current Keys (setKeyframe -insert on the selection) at 5: a key on the animated channel only, curve unchanged.",
    KP, """
c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
cmds.currentTime(5)
cmds.select(c)
cmds.setKeyframe(insert=True)
out_curves = sorted(cmds.keyframe(c, q=True, name=True))
out_times = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_samples = [cmds.getAttr(c + ".translateX", time=t) for t in (1, 3, 5, 7, 10)]
""")
MU = """
c = cmds.polyCube(n="box")[0]
cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
cmds.setKeyframe(c, attribute="rotateY", t=1, v=0)
cmds.setKeyframe(c, attribute="rotateY", t=10, v=90)
cmds.currentTime(4)
"""
MP = '{"issues": [111], "tol": {"out": 1e-4}, "skip": ["uvs"]}'
add("806_ek_mute_channel", "Mute translateX at frame 4 (mute box.tx): the channel holds 3 at other frames; rotateY still animates.",
    MP, MU + """
out_mute = cmds.mute(c + ".translateX")
out_q = cmds.mute(c + ".translateX", q=True)
cmds.currentTime(10)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateY")]
""")
add("807_ek_unmute", "Mute translateX then Unmute (mute -disable -force): the channel animates again.",
    MP, MU + """
cmds.mute(c + ".translateX")
cmds.mute(c + ".translateX", disable=True, force=True)
out_q = cmds.mute(c + ".translateX", q=True)
cmds.currentTime(10)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateY")]
out_mute_nodes = cmds.ls(type="mute")
""")
add("808_ek_mute_two_channels", "Mute translateX and rotateY at frame 4: both hold; mute -q lists them.",
    MP, MU + """
cmds.mute([c + ".translateX", c + ".rotateY"])
out_q = [cmds.mute(c + "." + a, q=True) for a in ("translateX", "rotateY", "translateY")]
cmds.currentTime(10)
out_values = [cmds.getAttr(c + ".translateX"), cmds.getAttr(c + ".rotateY")]
""")
add("809_ek_bake_driven_channel", "Key > Bake Channel (bakeResults box.ty -t 1:5) of a driven key channel driven by a keyed locator: time keys 1-5.",
    '{"issues": [128, 469], "tol": {"out": 1e-4}, "skip": ["uvs"]}', """
loc = cmds.spaceLocator(n="drv")[0]
cmds.setKeyframe(loc, attribute="translateX", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateX", t=5, v=4)
c = cmds.polyCube(n="box")[0]
cmds.setDrivenKeyframe(c + ".translateY", currentDriver=loc + ".translateX", driverValue=0, value=0)
cmds.setDrivenKeyframe(c + ".translateY", currentDriver=loc + ".translateX", driverValue=4, value=8)
cmds.bakeResults(c + ".translateY", t=(1, 5), sampleBy=1)
out_times = cmds.keyframe(c, attribute="translateY", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateY", q=True, valueChange=True)
out_driver = cmds.listConnections(c + ".translateY", source=True, destination=False)
""")
add("810_ek_bake_channel_sample2", "bakeResults on one channel of a constrained cube, -sampleBy 2 over 1:9, constraint kept.",
    '{"issues": [128, 469], "tol": {"out": 1e-4}, "skip": ["uvs"]}', """
loc = cmds.spaceLocator(n="drv")[0]
cmds.setKeyframe(loc, attribute="translateZ", t=1, v=0)
cmds.setKeyframe(loc, attribute="translateZ", t=9, v=8)
c = cmds.polyCube(n="box")[0]
cmds.pointConstraint(loc, c)
cmds.bakeResults(c + ".translateZ", t=(1, 9), sampleBy=2, simulation=True)
out_times = cmds.keyframe(c, attribute="translateZ", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateZ", q=True, valueChange=True)
""")
add("811_ek_step_key_next_prev", "Playback > Next / Previous Key (findKeyframe -which next / previous from frame 7) and first / last.",
    KP, FIVE + """
cmds.currentTime(7)
out_next = cmds.findKeyframe(c, which="next")
out_prev = cmds.findKeyframe(c, which="previous")
out_first = cmds.findKeyframe(c, which="first")
out_last = cmds.findKeyframe(c, which="last")
cmds.currentTime(out_next)
out_time = cmds.currentTime(q=True)
""")
add("812_ek_step_key_wrap", "findKeyframe -which next from the last key wraps to the first; -which previous from the first wraps to the last.",
    KP, FIVE + """
out_next_last = cmds.findKeyframe(c, which="next", time=(20, 20))
out_prev_first = cmds.findKeyframe(c, which="previous", time=(1, 1))
out_next_attr = cmds.findKeyframe(c, attribute="translateX", which="next", time=(5, 5))
""")

# ---- rig control
CP = '{"issues": [103, 104], "tol": {"out": 1e-4}, "skip": ["uvs"]}'
CB = """
c = cmds.polyCube(n="box")[0]
"""
add("813_rc_character_options", "Control > Create Character Set (option box defaults: exclude visibility and scale): members.",
    CP, CB + """
out_char = cmds.character(c, name="hero", excludeVisibility=True, excludeScale=True)
out_members = sorted(cmds.character("hero", q=True))
out_type = cmds.nodeType("hero")
""")
add("814_rc_character_all_keyable", "character -name hero on a cube with no excludes: every keyable channel (translate, rotate, scale, visibility).",
    CP, CB + """
cmds.character(c, name="hero")
out_members = sorted(cmds.character("hero", q=True))
""")
add("815_rc_character_channels", "character box.tx box.ry -name hero: a character set from two channels.",
    CP, CB + """
cmds.character(c + ".translateX", c + ".rotateY", name="hero")
out_members = sorted(cmds.character("hero", q=True))
""")
add("816_rc_character_add_remove", "Add to Character Set (a sphere's translate) and Remove from Character Set (box.tx).",
    CP, CB + """
s = cmds.polySphere(n="ball")[0]
cmds.character(c, name="hero", excludeVisibility=True, excludeScale=True)
cmds.character(s + ".translateX", s + ".translateY", add="hero")
cmds.character(c + ".translateX", remove="hero")
out_members = sorted(cmds.character("hero", q=True))
""")
add("817_rc_character_select_members", "Control > Select Character Set Members: select the objects of the set's members.",
    CP, CB + """
s = cmds.polySphere(n="ball")[0]
cmds.character(c, s, name="hero", excludeVisibility=True, excludeScale=True)
cmds.select(clear=True)
cmds.select(cmds.character("hero", q=True, nodesOnly=True))
out_sel = sorted(cmds.ls(selection=True))
out_nodes = sorted(cmds.character("hero", q=True, nodesOnly=True))
""")
add("818_rc_character_key", "setKeyframe on the character set at 1 and 10 (box moved): every member channel keyed.",
    CP, CB + """
cmds.character(c, name="hero", excludeVisibility=True, excludeScale=True)
cmds.setKeyframe("hero", t=1)
cmds.move(5, 0, 0, c)
cmds.setKeyframe("hero", t=10)
out_curves = len(cmds.keyframe(c, q=True, name=True) or [])
out_tx = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
out_times = cmds.keyframe(c, attribute="rotateZ", q=True, timeChange=True)
""")
RV = """import maya.cmds as cmds
import maya.mel as mel
"""
RIP = '{"issues": [112, 280], "tol": {"out": 1e-4}, "skip": ["uvs"]}'
add("819_rc_rivet_vertex", "Constrain > Rivet on a plane vertex (2027 uvPin): a locator at the vertex.",
    RIP, """
p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
cmds.move(1, 2, 0, p)
cmds.select(p + ".vtx[4]")
mel.eval("Rivet")
locs = [cmds.listRelatives(s, parent=True)[0] for s in cmds.ls(type="locator")]
out_count = len(locs)
out_pos = [cmds.xform(l, q=True, ws=True, t=True) for l in locs]
""", RV)
add("820_rc_rivet_face", "Constrain > Rivet on a plane face: a locator at the face centre.",
    RIP, """
p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
cmds.select(p + ".f[3]")
mel.eval("Rivet")
locs = [cmds.listRelatives(s, parent=True)[0] for s in cmds.ls(type="locator")]
out_count = len(locs)
out_pos = [cmds.xform(l, q=True, ws=True, t=True) for l in locs]
""", RV)
add("821_rc_rivet_follows", "Rivet on a vertex, then move that vertex up 1 and the plane 3 in x: the locator follows.",
    RIP, """
p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
cmds.select(p + ".vtx[4]")
mel.eval("Rivet")
loc = cmds.listRelatives(cmds.ls(type="locator")[0], parent=True)[0]
cmds.move(0, 1, 0, p + ".vtx[4]", relative=True)
cmds.move(3, 0, 0, p, relative=True)
out_pos = cmds.xform(loc, q=True, ws=True, t=True)
""", RV)
add("822_rc_proximity_pin", "Constrain > Proximity Pin (plane then locator selected), then move the plane: pinned locator's world position.",
    RIP, """
p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
loc = cmds.spaceLocator(n="pinMe")[0]
cmds.move(0.5, 0.25, 0.5, loc)
cmds.select(p, loc)
mel.eval("ProximityPin")
cmds.move(0, 2, 0, p, relative=True)
locs = sorted(cmds.listRelatives(s, parent=True)[0] for s in cmds.ls(type="locator"))
out_locs = locs
out_pos = [cmds.xform(l, q=True, ws=True, t=True) for l in locs]
""", RV)
add("823_rc_closest_point", "Constrain > Closest Point (sphere then locator selected): the output locator sits on the sphere nearest the input.",
    RIP, """
s = cmds.polySphere(r=1, sx=16, sy=16, n="ball")[0]
loc = cmds.spaceLocator(n="probe")[0]
cmds.move(3, 0, 0, loc)
cmds.select(s, loc)
mel.eval("ClosestPointOn")
locs = sorted(cmds.listRelatives(x, parent=True)[0] for x in cmds.ls(type="locator"))
out_locs = locs
out_pos = [cmds.xform(l, q=True, ws=True, t=True) for l in locs]
""", RV)
RT = """
a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(4, 0, 0, b)
cmds.move(0, 2, 0, a)
t = cmds.polyCube(n="box")[0]
"""
add("824_rc_remove_target_cmd", "pointConstraint with two targets, then -remove tgtB: one target, box at tgtA.",
    RIP, RT + """
pc = cmds.pointConstraint(a, b, t)[0]
out_before = cmds.xform(t, q=True, ws=True, t=True)
cmds.pointConstraint(b, t, e=True, remove=True)
out_targets = cmds.pointConstraint(pc, q=True, targetList=True)
out_pos = cmds.xform(t, q=True, ws=True, t=True)
""", RV)
add("825_rc_remove_target_menu", "Constrain > Remove Target (tgtB and box selected) on a parentConstraint with two targets.",
    RIP, RT + """
cmds.rotate(0, 90, 0, b)
pc = cmds.parentConstraint(a, b, t)[0]
cmds.select(b, t)
mel.eval("RemoveConstraintTarget")
out_targets = cmds.parentConstraint(pc, q=True, targetList=True)
out_pos = cmds.xform(t, q=True, ws=True, t=True)
out_rot = cmds.xform(t, q=True, ws=True, ro=True)
""", RV)
add("826_rc_remove_last_target", "Remove Target on an orientConstraint's only target: the constraint node remains with no targets.",
    RIP, RT + """
cmds.rotate(0, 0, 30, a)
oc = cmds.orientConstraint(a, t)[0]
cmds.select(a, t)
mel.eval("RemoveConstraintTarget")
out_exists = cmds.objExists(oc)
out_targets = cmds.orientConstraint(t, q=True, targetList=True) if out_exists else None
out_rot = cmds.xform(t, q=True, ws=True, ro=True)
""", RV)

for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
