"""Parity coverage batch 17 (parity scenarios 2800-2855): nCloth / nComponent texture and per-vertex maps, Convert
Texture to Vertex Map / Vertex to Texture Map, Tearable Surface attributes, Update PSD Networks, Convert PSD to File
Texture, reference proxies. Values from Maya 2027.3."""

import os
import struct
import tempfile
from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'
RAMP_PV = [0.0] * 4 + [0.1333] * 4 + [0.4667] * 4 + [1.0] * 4       # Maya 2027.3, rows 2800-2823


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _cloth():
    pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=3, sy=3)[0]
    cmds.select(pl)
    cmds.nClothCreate()
    return pl, cmds.ls(type="nCloth")[0]


def _ramp():
    r = cmds.shadingNode("ramp", asTexture=True, n="rmp")
    for i, (p, c) in enumerate(((0.0, 0.0), (0.5, 0.2), (1.0, 1.0))):
        cmds.setAttr(r + ".colorEntryList[%d].position" % i, p)
        cmds.setAttr(r + ".colorEntryList[%d].color" % i, c, c, c, type="double3")
    cmds.setAttr(r + ".alphaIsLuminance", 1)
    return r


def _rounded(values):
    return [round(v, 4) for v in values or []]


def test_cloth_map_attributes():
    _new()
    _pl, cs = _cloth()
    assert cmds.getAttr(cs + ".bounceMapType") == 2 and cmds.getAttr(cs + ".bouncePerVertex") is None
    assert abs(cmds.getAttr(cs + ".thicknessMap") - 0.1) < 1e-6
    cmds.setAttr(cs + ".massPerVertex", [0.5] * 16, type="doubleArray")
    cmds.setAttr(cs + ".massMapType", 1)
    assert cmds.getAttr(cs + ".massPerVertex") == [0.5] * 16 and cmds.getAttr(cs + ".massMapType") == 1
    r = _ramp()
    cmds.connectAttr(r + ".outAlpha", cs + ".bounceMap")
    assert cmds.listConnections(cs + ".bounceMap", plugs=True) == ["rmp.outAlpha"]
    assert cmds.listConnections(cs + ".bounceMap") == ["rmp"]
    cmds.disconnectAttr(r + ".outAlpha", cs + ".bounceMap")
    assert cmds.listConnections(cs + ".bounceMap") is None


def test_cloth_texture_to_vertex_map():
    _new()
    pl, cs = _cloth()
    cmds.connectAttr(_ramp() + ".outAlpha", cs + ".bendMap")
    cmds.select(pl)
    cmds.nClothTextureMapToVtxMap("bendMap", '""')
    assert _rounded(cmds.getAttr(cs + ".bendPerVertex")) == RAMP_PV                             # row 2800
    assert cmds.getAttr(cs + ".bendMapType") == 2
    cmds.select(cs)
    try:
        cmds.nClothTextureMapToVtxMap("bendMap", '""')
    except RuntimeError as ex:
        assert "Must select nCloth objects" in str(ex)
    else:
        raise AssertionError("an nCloth node selection must fail like Maya's")


def test_checker_sampling():
    _new()
    pl, cs = _cloth()
    chk = cmds.shadingNode("checker", asTexture=True, n="chk")
    cmds.connectAttr(chk + ".outAlpha", cs + ".massMap")
    cmds.select(pl)
    cmds.nClothTextureMapToVtxMap("massMap", '""')
    # Maya 2027.3 (colorAtPoint of the default checker at the 3 x 3 plane's vertex UVs)
    assert _rounded(cmds.getAttr(cs + ".massPerVertex")) == [0.5] * 5 + [1.0, 0.0] + [0.5] * 2 + [0.0, 1.0] + [0.5] * 5


def test_component_maps():
    _new()
    pl, _cs = _cloth()
    cmds.select(pl + ".vtx[0:3]")
    cmds.nConstraintTransform()
    assert cmds.ls(type="nComponent") == ["nComponent1"] and cmds.nodeType("nComponent1") == "nComponent"
    assert cmds.getAttr("nComponent1.strengthMapType") == 2 and cmds.getAttr("nComponent1.strength") == 1.0
    cmds.connectAttr(_ramp() + ".outAlpha", "nComponent1.glueStrengthMap")
    cmds.select(pl)
    cmds.nComponentTextureMapToVtxMap("glueStrengthMap")
    assert _rounded(cmds.getAttr("nComponent1.glueStrengthPerVertex")) == RAMP_PV               # row 2821


def test_vertex_to_texture_map():
    _new()
    pl, cs = _cloth()
    cmds.setAttr(cs + ".bendMapType", 1)
    cmds.setAttr(cs + ".bendPerVertex", [0.05 * i for i in range(16)], type="doubleArray")
    cmds.select(pl)
    with tempfile.TemporaryDirectory() as d:
        rule = cmds.workspace(fileRuleEntry="sourceImages")
        cmds.workspace(fileRule=["sourceImages", d])
        try:
            cmds.nClothVtxMapToTextureMap("1", "{", '"bendMap",', '"bend",', '"0",', '""', "}")
            f = cmds.listConnections(cs + ".bendMap", plugs=True)
            assert f and f[0].endswith(".outAlpha") and cmds.getAttr(cs + ".bendMapType") == 1   # rows 2824-2847
            path = cmds.getAttr(f[0].split(".")[0] + ".fileTextureName")
            assert os.path.isfile(path) and os.path.basename(path) == cs + "_vtx_bendMap1.png"
            img = bpy.data.images.load(path)
            try:
                px = list(img.pixels[:])      # GUI Maya's 8-bit image: the value at each pixel centre, rounded down
                assert round(px[0] * 255) == 0 and round(px[5 * 4] * 255) == 1 and round(px[4 * 4] * 255) == 0
                assert round(px[-4] * 255) == 190
            finally:
                bpy.data.images.remove(img)
            cmds.select(pl)
            cmds.nClothVtxMapToTextureMap("1", "{", '"bendMap",', '"bend",', '"0",', '""', "}")
            assert os.path.isfile(os.path.join(d, cs + "_vtx_bendMap2.png"))     # never overwrites an image
        finally:
            cmds.workspace(fileRule=["sourceImages", rule])


def test_tearable_surface_attributes():
    _new()
    pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=2, sy=2)[0]
    cmds.select(pl)
    cmds.nClothCreate()
    cmds.select(pl)
    cmds.nConstraintTearableSurface()
    dc = cmds.ls(type="dynamicConstraint")[0]
    got = [cmds.getAttr(dc + "." + a) for a in ("constraintMethod", "connectionMethod", "glueStrength", "strength",
                                                "tangentStrength", "componentRelation", "connectWithinComponent")]
    assert got == [0, 1, 0.1, 20.0, 10.0, 1, True]                                                # row 2848
    assert len(cmds.ls(type="nComponent")) == 1


def _psd(path):
    """Two 8 x 8 layers (red under blue), raw channels."""
    n = 64
    recs, data = b"", b""
    for name, rgb in (("red", (255, 0, 0)), ("blue", (0, 0, 255))):
        chans = [(-1, b"\xff" * n)] + [(i, bytes([rgb[i]]) * n) for i in range(3)]
        recs += struct.pack(">iiiiH", 0, 0, 8, 8, 4)
        for cid, px in chans:
            recs += struct.pack(">hI", cid, len(px) + 2)
            data += struct.pack(">H", 0) + px
        extra = struct.pack(">II", 0, 0) + bytes([len(name)]) + name.encode()
        extra += b"\0" * (-(len(name) + 1) % 4)
        recs += b"8BIMnorm" + bytes([255, 0, 0, 0]) + struct.pack(">I", len(extra)) + extra
    info = struct.pack(">h", 2) + recs + data
    info += b"\0" * (len(info) % 2)
    lmi = struct.pack(">I", len(info)) + info + struct.pack(">I", 0)
    merged = struct.pack(">H", 0) + bytes([0]) * n + bytes([0]) * n + bytes([255]) * n
    with open(path, "wb") as fh:
        fh.write(b"8BPS" + struct.pack(">H6xHIIHH", 1, 3, 8, 8, 8, 3) + struct.pack(">II", 0, 0)
                 + struct.pack(">I", len(lmi)) + lmi + merged)


def test_psd_update_and_convert():
    _new()
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "layers2.psd")
        _psd(p)
        m = cmds.shadingNode("lambert", asShader=True, n="mat")
        t = cmds.shadingNode("psdFileTex", asTexture=True, n="psd1")
        cmds.setAttr(t + ".fileTextureName", p, type="string")
        cmds.connectAttr(t + ".outColor", m + ".color")
        cmds.select(t)
        cmds.UpdatePSDTextureItem()
        assert cmds.listConnections(m + ".color", plugs=True) == ["psd1.outColor"]               # row 2849
        rule = cmds.workspace(fileRuleEntry="images")
        cmds.workspace(fileRule=["images", os.path.join(d, "images")])
        try:
            cmds.select(t)
            cmds.HypershadeConvertPSDToFileTexture()
        finally:
            cmds.workspace(fileRule=["images", rule])
        assert cmds.listConnections(m + ".color", plugs=True) == ["file1.outColor"]              # row 2851
        assert cmds.ls(sl=True) == ["file1"] and "psd1" not in cmds.ls(textures=True)
        img = cmds.getAttr("file1.fileTextureName")
        assert os.path.basename(img) == "layers2_Composite.png" and os.path.isfile(img)


def _source(d, name, make):
    cmds.file(new=True, force=True)
    make()
    cmds.file(rename=os.path.join(d, name + ".ma"))
    return cmds.file(save=True, type="mayaAscii", force=True)


def test_reference_proxies():
    _new()
    with tempfile.TemporaryDirectory() as d:
        hi = _source(d, "px_hi", lambda: cmds.polyCube(n="box"))
        lo = _source(d, "px_lo", lambda: cmds.polySphere(n="ball"))
        cmds.file(new=True, force=True)
        cmds.file(hi, reference=True, namespace="prop")
        rn = cmds.referenceQuery(hi, referenceNode=True)
        assert cmds.proxyAdd('"%s"' % rn, '"%s"' % lo, '"lo"') == "proploRN"
        assert sorted(cmds.ls(type="reference")) == ["propRN", "proploRN"]                       # row 2852
        assert cmds.ls(type="proxyManager") == ["propPM"] and cmds.ls(sl=True) == ["propPM"]
        assert cmds.getAttr("propRN.proxyTag") == "original" and cmds.getAttr("proploRN.proxyTag") == "lo"
        assert cmds.referenceQuery("proploRN", isLoaded=True) is False
        cmds.proxySwitch('"proploRN"')
        assert cmds.referenceQuery("proploRN", isLoaded=True) is True                              # row 2853
        assert cmds.referenceQuery("propRN", isLoaded=True) is False
        assert "prop:ball" in cmds.ls(transforms=True) and "prop:box" not in cmds.ls(transforms=True)
        try:
            cmds.proxyRemove('"proploRN"')
        except RuntimeError as ex:
            assert "active proxy" in str(ex)
        else:
            raise AssertionError("the active proxy can't be removed")
        cmds.proxyRemove('"propRN"')
        assert cmds.ls(type="reference") == ["proploRN"]
