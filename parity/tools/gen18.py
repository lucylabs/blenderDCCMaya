"""Generate batch-18 parity scenarios (2900+) into parity/scenarios/.

The Graph Editor, Dope Sheet and Trax Editor menu-bar items whose command string is now known:
master/maya2027_editor_commands.json holds ``menuItem -q -command`` of every item of those editors (dumped in GUI Maya
by master/maya_dump_editor_commands.py). Each scenario runs the item's exact command string with ``maya.mel.eval`` on
the scene the menu expects (keys picked with selectKey, Trax clips picked with select).

Some commands exist only once the editor's UI is built (traxTrim, copyClipChannelOffsets, createCharacterSummary,
makeReferenceBufferCurve) or need GUI state (the Graph Editor's offset / clamp option variables, a Trax match node):
headless mayapy records the error (``out_err``) and the row is ``unverified`` until gui_record.py records it.

``--notes`` rewrites the "Not scriptable" / "Plug-ins skipped" / "Not attempted yet" sections at the end of
report_batch18.md (gen17's lists plus NOT_SCRIPTABLE18 / LEFT18 below)."""
import json
import os
import sys

ROOT = "/DATA/lucylabs/experiments/BlenderDCC"
OUT = ROOT + "/parity/scenarios"
GUI = "the menu command needs the editor's UI (%s): record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, extra)


def add(slug, desc, menu, body, **extra):
    SPECS.append((slug, desc, menu, body, extra))


def editor_commands():
    with open(ROOT + "/master/maya2027_editor_commands.json") as f:
        return {k: v["command"] for k, v in json.load(f)["items"].items()}


CMD = editor_commands()


def safe(cmd):
    """mel.eval of a menu command that errors in headless mayapy: the error is recorded, the scene dumped."""
    return 'try:\n    mel.eval(%r)\n    out_err = False\nexcept RuntimeError:\n    out_err = True\n' % cmd


def run(cmd):
    return 'mel.eval(%r)\n' % cmd


# --- Graph Editor / Dope Sheet: keys ----------------------------------------------------------------------------------
KEYS = ('c = cmds.polyCube(n="box")[0]\n'
        'for t, v in ((1, 0), (5, 4), (10, 4), (15, 4), (20, 9), (25, 2), (30, 2), (35, 2)):\n'
        '    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)\n'
        'for t, v in ((1, 1), (10, 1), (20, 1), (30, 5)):\n'
        '    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)\n'
        'cmds.select(c)\ncmds.selectKey(clear=True)\n')


def pick(*picks):
    return "".join('cmds.selectKey(c, attribute="%s", t=(%s, %s), add=True)\n' % (a, t0, t1) for a, t0, t1 in picks)


KQ = ('out_keys = [(a, cmds.keyframe(c, attribute=a, q=True, timeChange=True), [round(v, 4) for v in cmds.keyframe(c, attribute=a, q=True, valueChange=True)]) for a in ("translateX", "translateY")]\n'
      'out_ksel = [(a, [round(t, 4) for t in cmds.keyframe(c, attribute=a, q=True, selected=True, timeChange=True) or []]) for a in ("translateX", "translateY")]\n')
RIPLIM = ("Maya closes the gap with two keys one tick (1/141120000 s) apart; Blender merges keys closer than 0.01 "
          "frame (FCurve.update), so the kit's second key sits 0.0101 frames after the first")
OFFSETGUI = GUI % "the offset-curves command evaluates its argument commandMode=animcurve_utilities.eCommandMode... in the Script Editor's namespace, where GUI Maya has animcurve_utilities imported; headless mayapy stops with NameError (with it imported, the selected keys move +1 frame)"
CLAMPGUI = GUI % "Clamp Curves clamps the selected keys to the option box's min / max option variables, which GUI Maya initialises; headless mayapy clamps to 0"

for ed, key in (("Graph Editor", "ge"), ("Dope Sheet", "ds")):
    item = ed + "/Keys/Remove Key/Ripple Delete"
    picks = (("translateX", 5, 20), ("translateY", 10, 10)) if key == "ge" else (("translateX", 10, 15),)
    add(key + "_ripple_delete", "%s (%s): keys of %s picked; the keys in the picked range go, later keys move back "
        "by its length." % (item.replace("/", " > "), CMD[item], " and ".join("%s %s-%s" % p for p in picks)), [item],
        KEYS + pick(*picks) + run(CMD[item]) + KQ, limit=RIPLIM)
    item = ed + "/Keys/Remove Key/Redundant Keys"
    picks = (("translateX", 1, 35), ("translateY", 1, 30)) if key == "ge" else (("translateX", 5, 30),)
    add(key + "_redundant_keys", "%s (%s): picked keys whose value equals both neighbours' are removed." % (
        item.replace("/", " > "), CMD[item]), [item], KEYS + pick(*picks) + run(CMD[item]) + KQ)
for item, key in (("Dope Sheet/Channels/Offset Keys", "ds_offset_keys"), ("Graph Editor/Curves/Offset Curves", "ge_offset_curves")):
    add(key, "%s (%s) of tx keys 5-15 and the ty key at 20." % (item.replace("/", " > "), CMD[item]), [item],
        KEYS + pick(("translateX", 5, 15), ("translateY", 20, 20)) + safe(CMD[item]) + KQ, unverified=OFFSETGUI)
item = "Graph Editor/Curves/Clamp Curves"
add("ge_clamp_curves", "%s (%s) of tx keys 5-20." % (item.replace("/", " > "), CMD[item]), [item],
    KEYS + pick(("translateX", 5, 20)) + safe(CMD[item]) + KQ, unverified=CLAMPGUI)
item = "Graph Editor/Curves/Buffer Curve/Reference"
add("ge_buffer_curve_reference", "%s (%s) after a Snapshot and a key edit, then Swap Buffer Curve." % (
    item.replace("/", " > "), CMD[item]), [item],
    KEYS + pick(("translateX", 1, 35)) + 'cmds.bufferCurve(animation="keys", overwrite=True)\n'
    'cmds.keyframe(c, attribute="translateX", t=(20, 20), absolute=True, valueChange=12)\n' + safe(CMD[item]) +
    'cmds.bufferCurve(animation="keys", swap=True)\n' + KQ,
    unverified=GUI % "makeReferenceBufferCurve is defined by the Graph Editor's UI scripts; headless mayapy: Cannot find procedure")

# --- Trax Editor ------------------------------------------------------------------------------------------------------
TRAX = ('c = cmds.polyCube(n="box")[0]\n'
        'for t, v in ((1, 0), (12, 6), (24, 10)):\n'
        '    cmds.setKeyframe(c, attribute="translateX", t=t, v=v)\n'
        'for t, v in ((1, 0), (24, 5)):\n'
        '    cmds.setKeyframe(c, attribute="translateY", t=t, v=v)\n'
        'ch = cmds.character(c + ".translateX", c + ".translateY", n="char1")\n'
        'cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)\n'
        'sched = cmds.character(ch, q=True, scheduler=True)\n')
TWO = 'cmds.clipSchedule(sched, instance="clip1Source", start=30, track=1)\n'
TQ = ('out_sched = sorted(cmds.clipSchedule(sched, q=True) or [])\n'
      'out_clips = sorted(cmds.clip(q=True, allClips=True) or [])\n'
      'out_x = [round(cmds.getAttr(c + ".translateX", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]\n'
      'out_y = [round(cmds.getAttr(c + ".translateY", time=t), 4) for t in (1, 6, 12, 18, 24, 30, 36, 48, 53)]\n'
      'out_sel = cmds.ls(sl=True)\n')


def trax(slug, item, desc, pre, body, **extra):
    add(slug, "%s (%s): %s" % (item.replace("/", " > "), CMD[item].strip(), desc), [item] + extra.pop("more", []),
        TRAX + pre + body + TQ + extra.pop("q", ""), **extra)


trax("trax_split", "Trax Editor/Edit/Split", "clip1 picked, split at the current time 12.",
     "cmds.currentTime(12)\ncmds.select(cl)\n", run(CMD["Trax Editor/Edit/Split"]))
trax("trax_merge", "Trax Editor/Edit/Merge", "two instances of clip1 (frames 1 and 30) picked, merged into one clip.",
     TWO + 'cmds.select("clip1", "clip2")\n', run(CMD["Trax Editor/Edit/Merge"]),
     q='out_curves = sorted(cmds.ls(type="animCurve"))\n')
for i, (side, slug) in enumerate((("Before", "trax_trim_before"), ("After", "trax_trim_after"))):
    trax(slug, "Trax Editor/Edit/Trim " + side, "clip1 picked, trimmed at the current time 12.",
         "cmds.currentTime(12)\ncmds.select(cl)\n", safe(CMD["Trax Editor/Edit/Trim " + side]),
         unverified=GUI % "traxTrim is defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure")
trax("trax_copy_channel_offsets", "Trax Editor/Edit/Copy Channel Offsets", "clip1 then clip2 picked.",
     TWO + 'cmds.select("clip1", "clip2")\n', safe(CMD["Trax Editor/Edit/Copy Channel Offsets"]),
     unverified=GUI % "copyClipChannelOffsets is defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure")
trax("trax_group", "Trax Editor/Edit/Group", "two clips picked.", TWO + 'cmds.select("clip1", "clip2")\n',
     safe(CMD["Trax Editor/Edit/Group"]), q='out_chars = sorted(cmds.ls(type="character"))\n',
     unverified=GUI % "createCharacterSummary is defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure")
trax("trax_ungroup", "Trax Editor/Edit/Ungroup", "two clips grouped (Edit > Group), then Ungroup.",
     TWO + 'cmds.select("clip1", "clip2")\n', safe(CMD["Trax Editor/Edit/Group"]) + safe(CMD["Trax Editor/Edit/Ungroup"]),
     q='out_chars = sorted(cmds.ls(type="character"))\n',
     unverified=GUI % "createCharacterSummary / removeFromCharacterSummary are defined by the Trax Editor's UI scripts; headless mayapy: Cannot find procedure")
trax("trax_set_clip_ghost_root", "Trax Editor/Edit/Set Clip Ghost Root", "char1 the current character, the box picked.",
     'mel.eval(\'setCurrentCharacters {"char1"}\')\ncmds.select(c)\n', run(CMD["Trax Editor/Edit/Set Clip Ghost Root"]),
     q='out_ghost = sorted(cmds.ls(type="clipToGhostData"))\n'
       'out_gconn = sorted(cmds.listConnections(out_ghost[0], connections=True, plugs=True) or []) if out_ghost else []\n')
trax("trax_activate_keys", "Trax Editor/Modify/Activate/Deactivate Keys", "clip1 picked: its source clip's keys drive the character.",
     TWO + 'cmds.select("clip1")\n', run(CMD["Trax Editor/Modify/Activate/Deactivate Keys"]),
     q='out_active = cmds.clip(ch, q=True, active=True)\n')
trax("trax_match_clips", "Trax Editor/Modify/Match Clips", "the box set as clip ghost root, clip1 and clip2 picked.",
     TWO + 'mel.eval(\'setCurrentCharacters {"char1"}\')\ncmds.select(c)\nmel.eval(%r)\ncmds.select("clip1", "clip2")\n'
     % CMD["Trax Editor/Edit/Set Clip Ghost Root"], safe(CMD["Trax Editor/Modify/Match Clips"]),
     unverified=GUI % "doMatchClip needs the Trax Editor's match node; headless mayapy: No match node specified for char1")
trax("trax_time_warp", "Trax Editor/Create/Time Warp", "clip1 picked: a clip1_timeWarp curve (identity, ease in / out).",
     'cmds.select(cl)\n', run(CMD["Trax Editor/Create/Time Warp"]),
     q='out_curves = sorted(cmds.ls(type="animCurve"))\n'
       'out_tw = [(cmds.keyframe(n, q=True, timeChange=True), cmds.keyframe(n, q=True, valueChange=True)) for n in out_curves if "timeWarp" in n]\n')
trax("trax_cut", "Trax Editor/Edit/Cut", "clip1 of two picked.", TWO + 'cmds.select("clip1")\n',
     run(CMD["Trax Editor/Edit/Cut"]))
trax("trax_copy_paste", "Trax Editor/Edit/Paste", "Edit > Copy of clip1, then Paste with char1 picked (current time 50).",
     'cmds.select(cl)\nmel.eval(%r)\ncmds.currentTime(50)\ncmds.select(ch)\n' % CMD["Trax Editor/Edit/Copy"],
     run(CMD["Trax Editor/Edit/Paste"]), more=["Trax Editor/Edit/Copy"])

CACHE = ('import os\nimport shutil\nD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b18")\n'
         'C = os.path.join(D, "%s")\nshutil.rmtree(C, ignore_errors=True)\nos.makedirs(C)\n'
         'cmds.playbackOptions(min=1, max=5, animationStartTime=1, animationEndTime=5)\n'
         '_rule = cmds.workspace(fileRuleEntry="fileCache")\ncmds.workspace(fileRule=["fileCache", C])\n'
         'b = cmds.polyCube(n="box")[0]\nbend = cmds.nonLinear(b, type="bend", curvature=0)\n'
         'cmds.setKeyframe(bend[0], attribute="curvature", t=1, v=0)\ncmds.setKeyframe(bend[0], attribute="curvature", t=5, v=90)\n'
         'cmds.select(b)\n')
CQ = ('out_cf = sorted(cmds.ls(type="cacheFile"))\nout_en = [cmds.getAttr(n + ".enable") for n in out_cf]\n'
      'out_hc = sorted(cmds.ls(type="historySwitch"))\ncmds.currentTime(3)\n'
      'out_p3 = [round(v, 4) for v in cmds.pointPosition(b + ".vtx[2]", world=True)]\ncmds.currentTime(1)\n'
      'cmds.workspace(fileRule=["fileCache", _rule])\n')
item = "Trax Editor/Create/Geometry Cache"
add("trax_geometry_cache", "%s (%s, default options) of a bent, keyed cube." % (item.replace("/", " > "), CMD[item]), [item],
    CACHE % "trax_gc" + run(CMD[item]) + CQ, tol={"pos": 1e-3, "out": 1e-3})
item = "Trax Editor/Edit/Merge Cache Clips"
add("trax_merge_cache_clips", "%s (%s) of two geometry caches (Create > Geometry Cache twice) picked." % (
    item.replace("/", " > "), CMD[item]), [item],
    CACHE % "trax_mcc" + 'mel.eval("geometryCache")\ncmds.select(b)\nmel.eval("geometryCache")\n'
    'cmds.select(sorted(cmds.ls(type="cacheFile")))\n' + run(CMD[item]) +
    'out_names = [cmds.getAttr(n + ".cacheName") for n in sorted(cmds.ls(type="cacheFile"))]\n'
    'out_blend = sorted(cmds.ls(type="cacheBlend"))\n' + CQ, tol={"pos": 1e-3, "out": 1e-3})


def main():
    start = 2900
    for i, (slug, desc, menu, body, extra) in enumerate(SPECS):
        n = start + i
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu}
        for key in ("dump", "unverified", "limit"):
            if extra.get(key):
                parity[key] = extra[key]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\nimport maya.mel as mel\n' % (desc, parity)
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__" and "--notes" not in sys.argv:
    main()


# --- report_batch18.md notes ------------------------------------------------------------------------------------------
NOT_SCRIPTABLE18 = {
    "Graph Editor/Select/Only Curve": "a selection mask (selectType -animCurve true -animKeyframe false ...): UI state, "
                                      "headless mayapy's selectType -q -animCurve answers nothing",
}
LEFT18 = {
    "UV Editor/": "UV Editor menu commands aren't in master/maya2027_editor_commands.json yet (read them in GUI Maya first)",
    "Shape Editor/": "Shape Editor menu commands aren't in master/maya2027_editor_commands.json yet (read them in GUI Maya first)",
}


def notes():
    """Rewrite the notes at the end of report_batch18.md: every menu item still untested after batches 1-18."""
    sys.path.insert(0, ROOT + "/master")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_master
    import gen15
    import gen16
    import gen17
    data = json.load(open(ROOT + "/master/page/data.json"))
    covered = set()
    for f in os.listdir(OUT):
        if f.endswith(".py"):
            covered.update(build_master.scenario_paths(f[:-3]))
    rows = {"not scriptable": [], "plug-in": [], None: []}
    for it in data["items"]:
        if it["kind"] != "menu" or it["parity"] != "untested" or it["id"] in covered:
            continue
        kind, why = gen15.classify(it["id"])
        if kind is None and it["id"] in gen16.NOT_SCRIPTABLE16:
            kind, why = "not scriptable", gen16.NOT_SCRIPTABLE16[it["id"]]
        if kind is None and it["id"] in NOT_SCRIPTABLE18:
            kind, why = "not scriptable", NOT_SCRIPTABLE18[it["id"]]
        if kind is None:
            why = next((w for pre, w in list(LEFT18.items()) + list(gen17.LEFT17.items())
                        if it["id"].startswith(pre)), "")
        rows[kind].append((it["id"], why))
    rep = os.path.join(os.path.dirname(OUT), "report_batch18.md")
    text = open(rep).read().split("\n## Not scriptable")[0].rstrip() + "\n"
    text += ("\n## Not scriptable\n\nUntested menu items that only open a window / editor / tool or change UI state "
             "(no scriptable scene result): record nothing (%d).\n\n" % len(rows["not scriptable"]))
    text += "".join("- %s: %s\n" % r for r in rows["not scriptable"])
    text += ("\n## Plug-ins skipped\n\nHeavy or missing plug-ins (Muscle, MASH, XGen, Bifrost, mayaUsd, HumanIK, live "
             "links) (%d).\n\n" % len(rows["plug-in"]))
    text += "".join("- %s: %s\n" % r for r in rows["plug-in"])
    text += "\n## Not attempted yet\n\nScriptable but still untested (%d).\n\n" % len(rows[None])
    text += "".join("- %s: %s\n" % r if r[1] else "- %s\n" % r[0] for r in rows[None])
    open(rep, "w").write(text)
    print({k or "later": len(v) for k, v in rows.items()})


if __name__ == "__main__" and "--notes" in sys.argv:
    notes()
