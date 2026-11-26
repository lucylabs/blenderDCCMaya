import os
D = "/DATA/lucylabs/experiments/BlenderDCC/parity/scenarios"
H = "import maya.cmds as cmds\n"
S = {}
def add(name, doc, parity, body):
    S[name] = '"""%s"""\nPARITY = %s\n\n%s\n%s' % (doc, parity, H, body.strip() + "\n")

LIN = """
c = cmds.polyCube(n="box")[0]
cmds.move(2, 3, 4, c)
cmds.rotate(45, 0, 0, c)
out_set = cmds.currentUnit(linear="%s")
out_unit = cmds.currentUnit(q=True, linear=True)
out_full = cmds.currentUnit(q=True, linear=True, fullName=True)
out_t = cmds.getAttr(c + ".translate")[0]
out_ws = cmds.xform(c, q=True, ws=True, t=True)
out_bb = cmds.xform(c, q=True, ws=True, boundingBox=True)
"""
for i, (u, label) in enumerate([("mm", "millimetres"), ("m", "metres"), ("in", "inches"), ("ft", "feet")]):
    add("75%d_ut_linear_%s" % (i, u), "currentUnit -linear %s after a move in cm: getAttr / xform -ws / bbox read back in %s (scene stays in %s)." % (u, label, u),
        '{"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}', LIN % u)

add("754_ut_linear_mm_create", "currentUnit -linear mm, then polyCube -w 20 -h 10 -d 5 and move 10 mm: back in cm the cube is 2 x 1 x 0.5 at x = 1.",
    '{"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}', """
cmds.currentUnit(linear="mm")
c = cmds.polyCube(w=20, h=10, d=5, n="box")[0]
cmds.move(10, 0, 0, c)
out_mm = cmds.xform(c, q=True, ws=True, boundingBox=True)
cmds.currentUnit(linear="cm")
out_cm_bb = cmds.xform(c, q=True, ws=True, boundingBox=True)
out_cm_t = cmds.getAttr(c + ".translate")[0]
""")
add("755_ut_linear_in_setattr", "currentUnit -linear in, setAttr translateX 2 and move -r 0 1 0 (inches), back to cm: 5.08 / 2.54.",
    '{"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}', """
c = cmds.polyCube(n="box")[0]
cmds.currentUnit(linear="in")
cmds.setAttr(c + ".translateX", 2)
cmds.move(0, 1, 0, c, relative=True)
out_in = cmds.getAttr(c + ".translate")[0]
cmds.currentUnit(linear="cm")
out_cm = cmds.getAttr(c + ".translate")[0]
""")
add("756_ut_angle_rad_query", "currentUnit -angle rad after rotate 45 30 0: getAttr / xform -q -ro read back in radians (scene stays in rad).",
    '{"issues": [229], "tol": {"out": 1e-5}, "skip": ["uvs"]}', """
c = cmds.polyCube(n="box")[0]
cmds.rotate(45, 30, 0, c)
out_set = cmds.currentUnit(angle="rad")
out_unit = cmds.currentUnit(q=True, angle=True)
out_rx = cmds.getAttr(c + ".rotateX")
out_ro = cmds.xform(c, q=True, ro=True)
out_ro_ws = cmds.xform(c, q=True, ws=True, ro=True)
""")
add("757_ut_angle_rad_set", "currentUnit -angle rad, rotate 0.5 0 0 and setAttr rotateY 1.0 (radians), back to deg: 28.648 / 57.296.",
    '{"issues": [229], "tol": {"out": 1e-4}, "skip": ["uvs"]}', """
c = cmds.polyCube(n="box")[0]
cmds.currentUnit(angle="rad")
cmds.rotate(0.5, 0, 0, c)
cmds.setAttr(c + ".rotateY", 1.0)
out_rad = cmds.getAttr(c + ".rotate")[0]
cmds.currentUnit(angle="deg")
out_deg = cmds.getAttr(c + ".rotate")[0]
""")
TIME = """
c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 5), (48, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
cmds.currentTime(24)
out_set = cmds.currentUnit(time="%s"%s)
out_unit = cmds.currentUnit(q=True, time=True)
out_keys = cmds.keyframe(c, attribute="translateX", q=True, timeChange=True)
out_values = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
out_time = cmds.currentTime(q=True)
out_range = [cmds.playbackOptions(q=True, **{k: True}) for k in ("minTime", "maxTime", "animationStartTime",
                                                                  "animationEndTime")]
"""
add("758_ut_time_ntsc_keys", "Keys at 1 / 24 / 48 (film), currentUnit -time ntsc: keys keep their seconds (1.25 / 30 / 60), time 24 -> 30, ranges scaled.",
    '{"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}', TIME % ("ntsc", ""))
add("759_ut_time_pal_keys", "Keys at 1 / 24 / 48 (film), currentUnit -time pal (25 fps): keys, current time and playback ranges retimed.",
    '{"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}', TIME % ("pal", ""))
add("760_ut_time_game_keys", "Keys at 1 / 24 / 48 (film), currentUnit -time game (15 fps): keys 0.625 / 15 / 30.",
    '{"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}', TIME % ("game", ""))
add("761_ut_time_ntsc_no_update", "currentUnit -time ntsc -updateAnimation false: key frame numbers stay 1 / 24 / 48.",
    '{"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}', TIME % ("ntsc", ", updateAnimation=False"))
add("762_ut_time_48fps", "currentUnit -time 48fps: Maya names it 'show'; keys 2 / 48 / 96.",
    '{"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}', TIME % ("48fps", ""))
add("763_ut_time_ntsc_values", "After currentUnit -time ntsc the curve is the same in seconds: getAttr -time 15 / 30 / 45 = film 12 / 24 / 36.",
    '{"issues": [308], "tol": {"out": 1e-4}, "skip": ["uvs"]}', """
c = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (24, 5), (48, 10)):
    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
out_film = [cmds.getAttr(c + ".translateX", time=t) for t in (12, 24, 36)]
cmds.currentUnit(time="ntsc")
out_ntsc = [cmds.getAttr(c + ".translateX", time=t) for t in (15, 30, 45)]
""")
add("764_ut_playback_by", "playbackOptions -by 2, then -by 0.5: Playback By queried back.",
    '{"issues": [], "tol": {}}', """
cmds.playbackOptions(by=2)
out_by2 = cmds.playbackOptions(q=True, by=True)
cmds.playbackOptions(by=0.5)
out_by05 = cmds.playbackOptions(q=True, by=True)
""")
add("765_ut_playback_speed", "playbackOptions -playbackSpeed 0.5 -maxPlaybackSpeed 1, then -fps 25: speeds and fps queried back.",
    '{"issues": [308], "tol": {}}', """
cmds.playbackOptions(playbackSpeed=0.5, maxPlaybackSpeed=1)
out_ps = cmds.playbackOptions(q=True, playbackSpeed=True)
out_mps = cmds.playbackOptions(q=True, maxPlaybackSpeed=True)
cmds.playbackOptions(fps=25)
out_fps = cmds.playbackOptions(q=True, fps=True)
out_unit = cmds.currentUnit(q=True, time=True)
""")
for n, src in S.items():
    open(os.path.join(D, n + ".py"), "w").write(src)
print(len(S))
