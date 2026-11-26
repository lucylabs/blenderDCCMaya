"""Generate batch-17 parity scenarios (2800+) into parity/scenarios/.

Batch 16's "Not attempted yet" items whose command string is now known: master/maya2027_menu_commands.json holds the
``menuItem -q -command`` string of every main-menu item (dumped in GUI Maya). nCloth / nConstraint > Convert Texture
to Vertex Map (nClothTextureMapToVtxMap / nComponentTextureMapToVtxMap: a ramp on the map attribute sampled at each
vertex's UV into ``<attr>PerVertex``) and Convert Vertex to Texture Map (nClothVtxMapToTextureMap: needs the 3D Paint
tool's file texture, an error in headless mayapy, so ``unverified``), nConstraint > Tearable Surface, the PSD items
(a small layered PSD written by tools/gen17.py --psd into files/b17/), Reference Editor > Proxy (proxyAdd /
proxySwitch / proxyRemove) and Shape Editor > Edit > Group (ShapeEditorNewGroup). Each scenario runs the menu item's
exact command string with ``maya.mel.eval`` on the scene the menu expects.

``--notes`` rewrites the "Not scriptable" / "Plug-ins skipped" / "Not attempted yet" sections at the end of
report_batch17.md (gen16's lists plus LEFT17 below), so the master list shows what is still untested and why."""
import json
import os
import struct
import sys

ROOT = "/DATA/lucylabs/experiments/BlenderDCC"
OUT = ROOT + "/parity/scenarios"
B17 = ROOT + "/parity/files/b17"
GUI = "the menu command acts on UI state (%s): record in GUI Maya (gui_record.py)"
SPECS = []   # (slug, desc, menu, body, extra)


def add(slug, desc, menu, body, **extra):
    SPECS.append((slug, desc, menu, body, extra))


def menu_commands():
    with open(ROOT + "/master/maya2027_menu_commands.json") as f:
        return {k: v["command"] for k, v in json.load(f)["items"].items()}


CMD = menu_commands()
REFLIM = ("the kit's referenced mesh is the source file's linked data (read-only): its creation node keeps the file's "
          "name (polyCube1), Maya's is prop:polyCube1")
TEARLIM = ("Blender's cloth can't tear: Maya splits every vertex for the tear (polySplitVert before the nCloth, "
           "polyMergeVert / polySoftEdge after it, renumbering the output's edges); the kit keeps the mesh whole")
TOPT = 'out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))\n'
CLOTH = ('pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=3, sy=3)[0]\ncmds.select(pl)\nmel.eval("nClothCreate")\n'
         'cs = cmds.ls(type="nCloth")[0]\n')
# a V ramp black -> 0.2 grey (middle) -> white, alpha from luminance: the map's value at each vertex is easy to check
RAMP = ('r = cmds.shadingNode("ramp", asTexture=True, n="rmp")\n'
        'for i, (p, c) in enumerate(((0.0, 0.0), (0.5, 0.2), (1.0, 1.0))):\n'
        '    cmds.setAttr(r + ".colorEntryList[%d].position" % i, p)\n'
        '    cmds.setAttr(r + ".colorEntryList[%d].color" % i, c, c, c, type="double3")\n'
        'cmds.setAttr(r + ".alphaIsLuminance", 1)\n')
CONSTRAINT = 'cmds.select(pl + ".vtx[0:3]")\nmel.eval("nConstraintTransform")\nnc = cmds.ls(type="nComponent")[0]\n'


def mapq(node, base):
    return ('out_type = cmds.getAttr(%s + ".%sMapType")\n'
            'out_pv = [round(v, 4) for v in cmds.getAttr(%s + ".%sPerVertex") or []]\n'
            'out_src = cmds.listConnections(%s + ".%sMap", plugs=True)\nout_sel = cmds.ls(sl=True)\n'
            % (node, base, node, base, node, base))


def safe(cmd):
    """mel.eval of a menu command that errors in headless mayapy: the error is recorded, the scene dumped."""
    return 'try:\n    mel.eval(%r)\n    out_err = False\nexcept RuntimeError:\n    out_err = True\n' % cmd


# --- nCloth / nConstraint > Convert Texture to Vertex Map / Vertex to Texture Map ---------------------------------------
VTX2TEX = GUI % "nClothVtxMapToTextureMap paints the map into a 3D Paint file texture (paintAttributeOnObject); in headless mayapy it stops with \"No object matches name: .ftn\""
for item in sorted(k for k in CMD if k.startswith(("nCloth/Convert Texture to Vertex Map/", "nConstraint/Convert Texture to Vertex Map/"))):
    cmd = CMD[item]
    attr = cmd.split()[1]
    base = attr[:-3]
    comp = item.startswith("nConstraint")
    node = "nc" if comp else "cs"
    slug = "%s_tex2vtx_%s" % ("ncn" if comp else "ncl", base)
    add(slug, "%s (%s): a black-grey-white V ramp on %s.%s sampled at each vertex's UV into %sPerVertex." % (
        item.replace("/", " > "), cmd, "nComponent" if comp else "the nCloth", attr, base), [item],
        CLOTH + (CONSTRAINT if comp else "") + RAMP +
        'cmds.connectAttr(r + ".outAlpha", %s + ".%s")\ncmds.setAttr(%s + ".%sMapType", 2)\ncmds.select(pl)\n'
        'mel.eval(%r)\n' % (node, attr, node, base, cmd) + mapq(node, base))
for item in sorted(k for k in CMD if k.startswith(("nCloth/Convert Vertex to Texture Map/", "nConstraint/Convert Vertex to Texture Map/"))):
    cmd = CMD[item]
    attr = cmd.split('"')[1]
    base = attr[:-3]
    comp = item.startswith("nConstraint")
    node = "nc" if comp else "cs"
    slug = "%s_vtx2tex_%s" % ("ncn" if comp else "ncl", base)
    add(slug, "%s (%s) of per-vertex %s values (0, 0.05, ... 0.75)." % (item.replace("/", " > "), cmd, base), [item],
        CLOTH + (CONSTRAINT if comp else "") +
        'cmds.setAttr(%s + ".%sMapType", 1)\n'
        'cmds.setAttr(%s + ".%sPerVertex", [0.05 * i for i in range(16)], type="doubleArray")\ncmds.select(pl)\n'
        % (node, base, node, base) + safe(cmd) + mapq(node, base) +
        'out_files = sorted(cmds.ls(type="file"))\n', unverified=VTX2TEX)
add("ncn_tearable_surface", "nConstraint > Tearable Surface (nConstraintTearableSurface) of a selected nCloth plane.",
    ["nConstraint/Tearable Surface"], 'pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=2, sy=2)[0]\ncmds.select(pl)\n'
    'mel.eval("nClothCreate")\ncmds.select(pl)\nmel.eval(%r)\ndc = cmds.ls(type="dynamicConstraint")[0]\n'
    'out_dc = cmds.ls(type="dynamicConstraint")\nout_nc = len(cmds.ls(type="nComponent"))\n'
    'out_a = [cmds.getAttr(dc + "." + a) for a in ("constraintMethod", "connectionMethod", "glueStrength", "strength", '
    '"tangentStrength", "componentRelation", "connectWithinComponent")]\nout_sel = cmds.ls(sl=True)\n' % CMD["nConstraint/Tearable Surface"] + TOPT,
    limit=TEARLIM)

# --- PSD (files/b17/layers2.psd: two 8x8 layers, red under blue) ----------------------------------------------------------
PSD = ('import os\nD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b17")\n'
       'P = os.path.join(D, "layers2.psd")\nm = cmds.shadingNode("lambert", asShader=True, n="mat")\n'
       't = cmds.shadingNode("psdFileTex", asTexture=True, n="psd1")\ncmds.setAttr(t + ".fileTextureName", P, type="string")\n'
       'cmds.connectAttr(t + ".outColor", m + ".color")\ncmds.select(t)\n')
PSDQ = ('out_tex = sorted((n, cmds.nodeType(n)) for n in cmds.ls(textures=True))\n'
        'out_col = cmds.listConnections(m + ".color", plugs=True)\nout_sel = cmds.ls(sl=True)\n'
        'out_img = sorted(os.path.splitext(os.path.basename(cmds.getAttr(n + ".fileTextureName")))[0] for n in cmds.ls(type="file"))\n'
        'out_ls = [cmds.getAttr(n + ".layerSetName") for n in sorted(cmds.ls(type="psdFileTex"))]\n')
for item in ("Texturing/Update PSD Networks", "Hypershade/Edit/Update PSD Networks"):
    cmd = CMD.get(item, "HypershadeUpdatePSDNetworks")
    add(("tx" if item.startswith("Tex") else "hs") + "_update_psd_networks", "%s (%s) of a selected psdFileTex on a lambert." % (
        item.replace("/", " > "), cmd), [item], PSD + 'mel.eval(%r)\n' % cmd + PSDQ)
add("hs_convert_psd_to_file", "Hypershade > Edit > Convert PSD to File Texture (HypershadeConvertPSDToFileTexture) of a selected "
    "psdFileTex: a file texture of the Composite layer set in the images rule (Maya writes IFF, the kit PNG: the image name is compared).",
    ["Hypershade/Edit/Convert PSD to File Texture"], PSD.replace('cmds.select(t)\n', '') +
    '_rule = cmds.workspace(fileRuleEntry="images")\ncmds.workspace(fileRule=["images", os.path.join(D, "images")])\n'
    'cmds.select(t)\nmel.eval("HypershadeConvertPSDToFileTexture")\n' + PSDQ + 'cmds.workspace(fileRule=["images", _rule])\n')

# --- Reference Editor > Proxy ---------------------------------------------------------------------------------------------
RP = ('import os\nD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b17")\n'
      'os.makedirs(D, exist_ok=True)\ncmds.file(new=True, force=True)\nb = cmds.polyCube(n="box")[0]\ncmds.move(1, 0, 0, b)\n'
      'cmds.file(rename=os.path.join(D, "px_hi.ma"))\nhi = cmds.file(save=True, type="mayaAscii", force=True)\n'
      'cmds.file(new=True, force=True)\ns = cmds.polySphere(n="ball")[0]\ncmds.move(0, 2, 0, s)\n'
      'cmds.file(rename=os.path.join(D, "px_lo.ma"))\nlo = cmds.file(save=True, type="mayaAscii", force=True)\n'
      'cmds.file(new=True, force=True)\ncmds.file(hi, reference=True, namespace="prop")\nrn = cmds.referenceQuery(hi, referenceNode=True)\n')
RPQ = ('out_refs = sorted((r, cmds.referenceQuery(r, isLoaded=True), cmds.getAttr(r + ".proxyTag"), '
       'os.path.splitext(os.path.basename(cmds.referenceQuery(r, filename=True, withoutCopyNumber=True)))[0]) for r in cmds.ls(type="reference") if r != "sharedReferenceNode")\n'
       'out_pm = cmds.ls(type="proxyManager")\n' + TOPT)
add("ref_add_proxy", "Reference Editor > Proxy > Add Proxy (proxyAdd <ref node> <file> lo) of a referenced cube: a sphere proxy tagged lo.",
    ["Reference Editor/Proxy/Add Proxy"], RP + 'mel.eval(\'proxyAdd "%s" "%s" "lo"\' % (rn, lo))\n' + RPQ, limit=REFLIM)
add("ref_reload_proxy_as", "Reference Editor > Proxy > Reload Proxy as > lo (proxySwitch <proxy ref node>): the sphere proxy loaded instead of the cube.",
    ["Reference Editor/Proxy/Reload Proxy as"], RP + 'mel.eval(\'proxyAdd "%s" "%s" "lo"\' % (rn, lo))\n'
    'mel.eval(\'proxySwitch "proploRN"\')\n' + RPQ, limit=REFLIM.replace("polyCube1", "polySphere1"))
add("ref_remove_proxy", "Reference Editor > Proxy > Remove Proxy (proxyRemove <proxy ref node>) of the inactive lo proxy.",
    ["Reference Editor/Proxy/Remove Proxy"], RP + 'mel.eval(\'proxyAdd "%s" "%s" "lo"\' % (rn, lo))\n'
    'mel.eval(\'proxyRemove "proploRN"\')\n' + RPQ, limit=REFLIM,
    unverified=GUI % "proxyRemove leaves the proxy in place in headless mayapy (a deferred removal)")

# --- Shape Editor -----------------------------------------------------------------------------------------------------
add("se17_new_group", "Shape Editor > Edit > Group (ShapeEditorNewGroup: blendShapeCreateGroupForSelected) with a blend shape selected.",
    ["Shape Editor/Edit/Group"], 'b = cmds.polyCube(n="base")[0]\nt1 = cmds.polyCube(n="tgt")[0]\nt2 = cmds.polyCube(n="tgt2")[0]\n'
    'bs = cmds.blendShape(t1, t2, b, n="bs1")[0]\ncmds.select(bs)\nmel.eval("ShapeEditorNewGroup")\n'
    'out_td = [(i, cmds.getAttr(bs + ".targetDirectory[%d].directoryName" % i), cmds.getAttr(bs + ".targetDirectory[%d].childIndices" % i), '
    'cmds.getAttr(bs + ".targetDirectory[%d].parentIndex" % i)) for i in cmds.getAttr(bs + ".targetDirectory", multiIndices=True) or []]\n'
    'out_pd = [cmds.getAttr(bs + ".parentDirectory[%d]" % i) for i in cmds.getAttr(bs + ".parentDirectory", multiIndices=True) or []]\n'
    'out_sel = cmds.ls(sl=True)\n')


DROP = set()   # rows headless mayapy can't record (filled in after the first recording)
UNV = {"se17_new_group": GUI % "blendShapeCreateGroupForSelected groups the Shape Editor's selection; headless mayapy only renamed the root directory to \"Group\""}


def write_psd(path, w=8, h=8, layers=(("red", (255, 0, 0)), ("blue", (0, 0, 255)))):
    """A minimal layered Photoshop file (version 1, 8-bit RGB, raw channels): one layer per (name, colour)."""
    def pstr(s):
        b = bytes([len(s)]) + s.encode()
        return b + b"\0" * (-len(b) % 4)
    n = w * h
    recs, data = b"", b""
    for name, rgb in layers:
        chans = [(-1, b"\xff" * n)] + [(i, bytes([rgb[i]]) * n) for i in range(3)]
        recs += struct.pack(">iiiiH", 0, 0, h, w, len(chans))
        for cid, px in chans:
            recs += struct.pack(">hI", cid, len(px) + 2)
            data += struct.pack(">H", 0) + px
        extra = struct.pack(">II", 0, 0) + pstr(name)
        recs += b"8BIMnorm" + bytes([255, 0, 0, 0]) + struct.pack(">I", len(extra)) + extra
    info = struct.pack(">h", len(layers)) + recs + data
    info += b"\0" * (len(info) % 2)
    lmi = struct.pack(">I", len(info)) + info + struct.pack(">I", 0)
    top = layers[-1][1]
    merged = struct.pack(">H", 0) + b"".join(bytes([top[i]]) * n for i in range(3))
    out = b"8BPS" + struct.pack(">H6xHIIHH", 1, 3, h, w, 8, 3) + struct.pack(">I", 0) + struct.pack(">I", 0)
    out += struct.pack(">I", len(lmi)) + lmi + merged
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(out)


def main():
    write_psd(os.path.join(B17, "layers2.psd"))
    start = 2800
    for i, (slug, desc, menu, body, extra) in enumerate(SPECS):
        n = start + i
        if slug in DROP:
            continue
        name = "%d_%s.py" % (n, slug)
        parity = {"tol": extra.get("tol", {}), "skip": extra.get("skip", ["uvs"]), "menu": menu}
        if slug in UNV and not extra.get("unverified"):
            extra = dict(extra, unverified=UNV[slug])
        for key in ("dump", "unverified", "limit"):
            if extra.get(key):
                parity[key] = extra[key]
        head = '"""%s"""\nPARITY = %r\n\nimport maya.cmds as cmds\nimport maya.mel as mel\n' % (desc, parity)
        with open(os.path.join(OUT, name), "w") as f:
            f.write(head + "\n" + body)
    print(len(SPECS), "scenarios", start, "-", start + len(SPECS) - 1)


if __name__ == "__main__" and "--notes" not in sys.argv:
    main()


# --- report_batch17.md notes ------------------------------------------------------------------------------------------
NOGUI = ("editor menu item: its command string isn't in master/maya2027_menu_commands.json (main menus only) and no "
         "documented runtime command matches; read it in GUI Maya (menuItem -q -command on the editor's menu) first")
EFFECTS = ("not in the main-menu dump (Content Browser effects-asset items); read the command string in GUI Maya "
           "(menuItem -q -command) first")
LEFT17 = {
    "Modify/Asset/Publish Node": "PublishNode (doPublishNode) prompts for the published name (a dialog; batch 15's headless run stopped there)",
    "Trax Editor/Edit/Split": "clip -split: headless mayapy rejects every clip name (\"No clip with specified name\"); needs a GUI recording",
    "Graph Editor/": NOGUI, "Dope Sheet/": NOGUI, "UV Editor/": NOGUI, "Shape Editor/Shapes/Merge Targets": NOGUI,
    "Trax Editor/": NOGUI,
    "Effects/Apply Effect": EFFECTS, "Effects/Collide with Effect": EFFECTS,
    "Hypershade/Create/Color Utilities/Cpv Color": "no cpvColor node type in this Maya (a renderer plug-in node)",
    "Hypershade/Edit/Convert PSD to Layered Texture": "Maya 2027's PSD reader finds no layer sets in a hand-written layered PSD (layer names read as garbage without a 'luni' block, none at all with it): needs a PSD saved by Photoshop",
    "Reference Editor/Proxy/Switch Tag": "the tag-switch submenus' command strings aren't in the main-menu dump (Reference Editor); read them in GUI Maya first",
}


def notes():
    """Rewrite the notes at the end of report_batch17.md: every menu item still untested after batches 1-17."""
    sys.path.insert(0, ROOT + "/master")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import build_master
    import gen15
    import gen16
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
        if kind is None:
            why = next((w for pre, w in LEFT17.items() if it["id"].startswith(pre)), "")
        rows[kind].append((it["id"], why))
    rep = os.path.join(os.path.dirname(OUT), "report_batch17.md")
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
