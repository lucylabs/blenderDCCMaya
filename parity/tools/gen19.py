"""Generate batch-19 parity scenarios (3000+) into parity/scenarios/.

The UV Editor and Shape Editor menu-bar items still untested after batch 18. Their menus are built in Qt in Maya
2027, so the GUI ``menuItem -q -command`` dump (master/maya2027_editor_commands.json) has no command strings for them.
The commands below come from Maya's public documentation (UV Editor / Shape Editor menu reference, blendShape command
reference) and runtime command names read in mayapy with ``runTimeCommand -q -command``:

- UV Editor > Modify > Stack and Orient Shells: "stacks the selected UV shells on top of each other and rotates them so
  they face the same direction" (UV Editor reference): Orient Shells (UVOrientShells: texOrientShells), then Stack
  Shells (texStackShells). The menu's exact string is unconfirmed: ``unverified`` until read in GUI Maya.
- UV Editor > Image > Update PSD Networks: the Texturing menu's item (UpdatePSDTextureItem).
- Shape Editor > Shapes > Merge Targets: ``blendShape -e -mergeSource <i>... -mergeTarget <j>`` (blendShape command
  reference): target j becomes the weighted sum (current weights) of the source targets, plus its own delta when it
  isn't a source itself; the sources stay.
- Shape Editor > Create > Add Combination Target (AddCombinationTarget: performCombinationTargetAdd 0) and Shape Editor
  > Edit > Deselect All (ShapeEditorSelectNone: SelectNone; shapeEditor -e -cs shapePanel1): Add Combination Target
  reads the Shape Editor's tree-view selection (a headless no-op): ``unverified``.

``--notes`` rewrites the "Not scriptable" / "Plug-ins skipped" / "Not attempted yet" sections at the end of
report_batch19.md (gen18's lists plus NOT_SCRIPTABLE19 / LEFT19 below)."""
import os
import sys

ROOT = "/DATA/lucylabs/experiments/BlenderDCC"
OUT = ROOT + "/parity/scenarios"
GUI = "%s: record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, extra)


def add(slug, desc, menu, body, **extra):
    SPECS.append((slug, desc, menu, body, extra))


# --- UV Editor --------------------------------------------------------------------------------------------------------
UVQ = ('out_uv = [[round(v, 4) for v in cmds.polyEditUV(p + ".map[%d]" % i, q=True)] '
       'for i in range(cmds.polyEvaluate(p, uvcoord=True))]\n')
add("uve_stack_and_orient_shells", "UV Editor > Modify > Stack and Orient Shells (Orient Shells: UVOrientShells, "
    "then Stack Shells: texStackShells({})) of a cut plane's two shells, one turned 30 degrees and scaled.",
    ["UV Editor/Modify/Stack and Orient Shells"],
    'p = cmds.polyPlane(n="pl", w=2, h=1, sx=2, sy=1)[0]\n'
    'cmds.polyProjection(p + ".f[*]", type="Planar", md="y")\n'
    'cmds.polyMapCut(p + ".e[3]")\n'
    'sh = cmds.polyListComponentConversion(p + ".f[1]", toUV=True)\n'
    'cmds.polyEditUV(sh, scaleU=0.5, scaleV=0.8, pivotU=0.75, pivotV=0.5)\n'
    'cmds.polyEditUV(sh, rotation=True, angle=30, pivotU=0.75, pivotV=0.5)\n'
    'cmds.select(p + ".map[*]")\n'
    'try:\n    mel.eval("UVOrientShells")\n    mel.eval("texStackShells({})")\n    out_err = False\n'
    'except RuntimeError:\n    out_err = True\n' + UVQ,
    tol={"uv": 1e-3, "out": 1e-3},
    unverified=GUI % "the menu's command string isn't in the GUI dump (Qt menu); Orient then Stack per the UV Editor "
                     "reference, read the item's command in GUI Maya; headless mayapy stops in getComponentMask "
                     "(UV Editor selection mask)")

PSD = ('import os\n'
       'D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b17")\n'
       'P = os.path.join(D, "layers2.psd")\n'
       'm = cmds.shadingNode("lambert", asShader=True, n="mat")\n'
       't = cmds.shadingNode("psdFileTex", asTexture=True, n="psd1")\n'
       'cmds.setAttr(t + ".fileTextureName", P, type="string")\n'
       'cmds.connectAttr(t + ".outColor", m + ".color")\n'
       'cmds.select(t)\n'
       "mel.eval('UpdatePSDTextureItem')\n"
       'out_tex = sorted((n, cmds.nodeType(n)) for n in cmds.ls(textures=True))\n'
       'out_col = cmds.listConnections(m + ".color", plugs=True)\n'
       'out_sel = cmds.ls(sl=True)\n'
       'out_ls = [cmds.getAttr(n + ".layerSetName") for n in sorted(cmds.ls(type="psdFileTex"))]\n')
add("uve19_update_psd_networks", "UV Editor > Image > Update PSD Networks (UpdatePSDTextureItem, the Texturing menu's "
    "item) of a selected psdFileTex on a lambert.", ["UV Editor/Image/Update PSD Networks"], PSD)

# --- Shape Editor -----------------------------------------------------------------------------------------------------
BS = ('base = cmds.polyCube(n="base")[0]\n'
      'ts = []\n'
      'for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):\n'
      '    t = cmds.duplicate(base, n="t%d" % i)[0]\n'
      '    cmds.move(x, y, 0, t + ".vtx[%d]" % (3 + i), r=True)\n'
      '    ts.append(t)\n'
      'bs = cmds.blendShape(ts, base, n="bs")[0]\n')
SHQ = ('def _shape(i):\n'
       '    for j in range(3):\n'
       '        cmds.setAttr(bs + ".w[%d]" % j, 1 if j == i else 0)\n'
       '    return [[round(c, 4) for c in cmds.pointPosition(base + ".vtx[%d]" % v)] for v in (3, 4, 5)]\n'
       'out_w = [round(cmds.getAttr(bs + ".w[%d]" % j), 4) for j in range(3)]\n'
       'out_shapes = [_shape(i) for i in range(3)]\n'
       'for j, w in enumerate(out_w):\n'
       '    cmds.setAttr(bs + ".w[%d]" % j, w)\n'
       'out_alias = cmds.aliasAttr(bs, q=True)\n')
for slug, src, dst, w0, why in (
        ("sh19_merge_targets_into_source", [0, 1], 0, 1, "targets t0 and t1 merged into t0"),
        ("sh19_merge_targets_into_other", [0, 2], 1, 1, "targets t0 and t2 merged into t1"),
        ("sh19_merge_targets_weighted", [1, 2], 1, 0.5, "targets t1 and t2 merged into t1, t2 at weight 0.75")):
    add(slug, "Shape Editor > Shapes > Merge Targets (blendShape -e -mergeSource %s -mergeTarget %d): %s (target "
        "meshes deleted; t0 at %s, t1 at 0.25)." % (" -mergeSource ".join(map(str, src)), dst, why, w0),
        ["Shape Editor/Shapes/Merge Targets"],
        BS + 'cmds.delete(ts)\n'
        'cmds.setAttr(bs + ".w[0]", %s)\ncmds.setAttr(bs + ".w[1]", 0.25)\n' % w0 +
        ('cmds.setAttr(bs + ".w[2]", 0.75)\n' if slug.endswith("weighted") else '') +
        'cmds.blendShape(bs, e=True, mergeSource=%r, mergeTarget=%d)\n' % (src, dst) + SHQ,
        dump=["blendshape"])

add("sh19_add_combination_target", "Shape Editor > Create > Add Combination Target (AddCombinationTarget: "
    "performCombinationTargetAdd 0) with targets t0 and t1 picked (bs.t0, bs.t1).",
    ["Shape Editor/Create/Add Combination Target"],
    BS + 'cmds.select(bs + ".t0", bs + ".t1")\n'
    'mel.eval("AddCombinationTarget")\n'
    'out_alias = cmds.aliasAttr(bs, q=True)\n'
    'cmds.setAttr(bs + ".w[0]", 1)\ncmds.setAttr(bs + ".w[1]", 1)\n'
    'out_wlast = [round(cmds.getAttr(bs + ".w[%d]" % i), 4) for i in cmds.getAttr(bs + ".weight", multiIndices=True)]\n',
    dump=["blendshape"],
    unverified=GUI % "performCombinationTargetAdd reads the Shape Editor's tree-view selection; headless mayapy adds "
                     "nothing")
add("sh19_deselect_all", "Shape Editor > Edit > Deselect All (ShapeEditorSelectNone: SelectNone; shapeEditor -e -cs "
    "shapePanel1) with the base mesh and the blend shape selected.",
    ["Shape Editor/Edit/Deselect All"],
    BS + 'cmds.select(base, bs)\n'
    'try:\n    mel.eval("ShapeEditorSelectNone")\nexcept RuntimeError:\n    pass\n'
    'out_sel = cmds.ls(sl=True)\n',
    unverified=GUI % "SelectNone calls changeSelectMode, a UI procedure headless mayapy lacks (the selection stays); "
                     "shapeEditor -e -cs needs the Shape Editor panel")


def main():
    start = 3000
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


# --- report_batch19.md notes ------------------------------------------------------------------------------------------
NOT_SCRIPTABLE19 = {
    "UV Editor/Create/Best Plane": "a tool (BestPlaneTexturingTool: polyBestPlaneTexturingTool): pick faces, then "
                                   "points that define the plane in the viewport",
    "UV Editor/Modify/Symmetrize": "opens the UV Symmetrize tool (SymmetrizeUV: performSymmetrizeUVOptions 0, a brush "
                                   "context)",
    "UV Editor/Select/Filter Selection/Faces of Selected Images": "a UV Editor display filter (shows only the faces of "
                                                                  "the selected texture image): view state",
    "UV Editor/Select/Filter Selection/Connected Faces": "a UV Editor display filter (shows only the faces sharing the "
                                                         "selected components): view state",
    "UV Editor/Edit/Reset UV Editor UI": "resets the UV Editor's UI preferences (UVEditorResetAllToDefault: "
                                         "resetUVEditorUIToDefault): option variables, no scene result",
    "UV Editor/Image/UV Snapshot...": "opens the UV Snapshot window (UVCreateSnapshot: performUVSnapshot); the result "
                                      "is an image file, not scene data",
}
LEFT19 = {}   # every UV Editor / Shape Editor item is now a scenario or not scriptable (Warp Image: gen16)


def notes():
    """Rewrite the notes at the end of report_batch19.md: every menu item still untested after batches 1-19."""
    sys.path.insert(0, ROOT + "/master")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import json
    import build_master
    import gen15
    import gen16
    import gen17
    import gen18
    data = json.load(open(ROOT + "/master/page/data.json"))
    covered = set()
    for f in os.listdir(OUT):
        if f.endswith(".py"):
            covered.update(build_master.scenario_paths(f[:-3]))
    rows = {"not scriptable": [], "plug-in": [], None: []}
    for it in data["items"]:
        if it["kind"] != "menu" or it["parity"] != "untested" or it["id"] in covered:
            continue
        kind, why = None, ""
        for table in (NOT_SCRIPTABLE19, gen18.NOT_SCRIPTABLE18, gen16.NOT_SCRIPTABLE16):
            if it["id"] in table:
                kind, why = "not scriptable", table[it["id"]]
                break
        if kind is None:
            kind, why = gen15.classify(it["id"])
        if kind is None:
            why = next((w for pre, w in list(LEFT19.items()) + list(gen17.LEFT17.items())
                        if it["id"].startswith(pre)), "")
        rows[kind].append((it["id"], why))
    rep = os.path.join(os.path.dirname(OUT), "report_batch19.md")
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
