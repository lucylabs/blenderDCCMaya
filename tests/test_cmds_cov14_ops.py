"""Parity coverage batch 14 (parity scenarios 2200-2337): File > Create Reference and the Reference Editor through
``file`` / ``referenceQuery``, Export All / Selection and Import, assets, Hypershade utility data nodes, Display
polygon / NURBS options, Stepped Preview, display / render layer members. Values from Maya 2027.3."""

import os
import tempfile
from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _near(a, b, tol=1e-4):
    return abs(a - b) < tol


def _transforms():
    return sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))


def _source(d, name, x=1):
    cmds.file(new=True, force=True)
    b = cmds.polyCube(n="box")[0]
    cmds.move(x, 0, 0, b)
    cmds.polySphere(n="ball")
    cmds.file(rename=os.path.join(d, name + ".ma"))
    return cmds.file(save=True, type="mayaAscii", force=True)


def test_reference_create_unload_reload_remove():
    _new()
    with tempfile.TemporaryDirectory() as d:
        p = _source(d, "src")
        cmds.file(new=True, force=True)
        cmds.file(p, reference=True, namespace="prop")
        rn = cmds.referenceQuery(p, referenceNode=True)
        assert rn == "propRN"                                                                    # row 2200
        assert cmds.referenceQuery(rn, namespace=True) == ":prop"
        assert _transforms() == ["prop:ball", "prop:box"]
        assert cmds.referenceQuery("prop:box", isNodeReferenced=True) is True
        assert cmds.listRelatives("prop:box", shapes=True) == ["prop:boxShape"]
        cmds.setAttr("prop:box.translateX", 5)
        cmds.file(unloadReference=rn)
        assert _transforms() == [] and cmds.referenceQuery(rn, isLoaded=True) is False             # row 2201
        cmds.file(loadReference=rn)
        assert _near(cmds.getAttr("prop:box.translateX"), 5)                                            # row 2202
        assert sorted(cmds.referenceQuery(rn, editNodes=True, editCommand="setAttr")) == ["|prop:box"]   # 2211
        cmds.file(p, reference=True, namespace="prop")
        assert sorted(cmds.ls(type="reference")) == ["propRN", "propRN1"]                          # row 2205
        cmds.file(p, removeReference=True)
        assert len(cmds.file(q=True, reference=True)) == 1                                         # row 2203


def test_reference_lock_clean_import():
    _new()
    with tempfile.TemporaryDirectory() as d:
        p = _source(d, "src2")
        cmds.file(new=True, force=True)
        cmds.file(p, reference=True, namespace="prop")
        rn = cmds.referenceQuery(p, referenceNode=True)
        cmds.setAttr("prop:box.translateX", 5)
        cmds.file(unloadReference=rn)
        cmds.file(cleanReference=rn)
        cmds.setAttr(rn + ".locked", 1)
        cmds.file(loadReference=rn)
        assert _near(cmds.getAttr("prop:box.translateX"), 1)                                            # row 2210
        assert cmds.getAttr(rn + ".locked") is True
        try:
            cmds.setAttr("prop:box.translateX", 3)
            failed = False
        except RuntimeError:
            failed = True
        assert failed                                                                              # row 2207
        cmds.file(unloadReference=rn)
        cmds.setAttr(rn + ".locked", 0)
        cmds.file(loadReference=rn)
        cmds.file(p, importReference=True)
        assert cmds.file(q=True, reference=True) == []                                             # row 2204
        assert _transforms() == ["prop:ball", "prop:box"]


def test_export_selection_and_import_namespace():
    _new()
    with tempfile.TemporaryDirectory() as d:
        cmds.polyCube(n="box")
        s = cmds.polySphere(n="ball")[0]
        cmds.move(0, 3, 0, s)
        cmds.select(s)
        p = cmds.file(os.path.join(d, "x.ma"), exportSelected=True, type="mayaAscii", force=True)
        cmds.file(new=True, force=True)
        cmds.polySphere(n="ball")
        cmds.file(p, i=True, namespace="imp")
        assert _transforms() == ["ball", "imp:ball"]                                               # rows 2215 / 2216
        assert _near(cmds.getAttr("imp:ball.translateY"), 3)
        assert cmds.ls(sl=True) == []


def test_assets():
    _new()
    a = cmds.polyCube(n="box")[0]
    c = cmds.polySphere(n="ball")[0]
    ct = cmds.container(n="asset1", addNode=[a])
    assert cmds.ls(sl=True) == ["asset1"]                                                          # row 2220
    cmds.container(ct, edit=True, addNode=[c])
    assert cmds.container(q=True, findContainer=[c]) == "asset1"
    cmds.container(ct, edit=True, publishAndBind=[a + ".translateX", "boxTx"])
    assert cmds.container(ct, q=True, bindAttr=True) == ["box.translateX", "boxTx"]                # row 2222
    cmds.container(ct, edit=True, unbindAndUnpublish=a + ".translateX")
    assert cmds.container(ct, q=True, bindAttr=True) is None                                       # row 2223
    cmds.container(ct, edit=True, current=True)
    assert cmds.container(q=True, current=True) == "asset1"
    cmds.ClearCurrentContainer()
    assert cmds.container(q=True, current=True) == ""                                              # row 2227
    dag = cmds.container(type="dagContainer", addNode=[a])
    assert dag == "box_AST" and cmds.nodeType(dag) == "dagContainer"                               # row 2219
    assert cmds.listRelatives(a, parent=True) == ["box_AST"]
    cmds.DeleteAllContainers()
    assert cmds.ls(type="container") == [] and "box" in _transforms()                              # row 2225


def test_shading_data_nodes_and_lights():
    _new()
    n = cmds.shadingNode("tripleShadingSwitch", asUtility=True)
    assert n == "tripleShadingSwitch1" and cmds.nodeType(n) == "tripleShadingSwitch"               # row 2270
    assert cmds.ls(sl=True) == [n]
    assert cmds.ls(type="tripleShadingSwitch") == [n]
    cmds.pointLight(n="pl1")
    assert cmds.ls(lights=True) == ["plShape1"]                                                    # row 2281
    m = cmds.shadingNode("lambert", asShader=True, n="mat")
    f = cmds.shadingNode("file", asTexture=True, n="tex1")
    cmds.shadingNode("checker", asTexture=True, n="tex2")
    cmds.connectAttr(f + ".outColor", m + ".color")
    cmds.delete(cmds.ls(textures=True))                                                            # row 2277
    assert cmds.ls(textures=True) == []


def test_display_options():
    _new()
    b = cmds.polyCube(n="box")[0]
    shp = cmds.listRelatives(b, shapes=True)[0]
    cmds.select(b)
    cmds.polyOptions(displayWarp=True)
    assert cmds.getAttr(shp + ".displayNonPlanar") is True                                         # row 2230
    cmds.polyOptions(displayItemNumbers=(0, 0, 0, 1))
    assert cmds.getAttr(shp + ".displayItemNumbers") == 1 << 28                                    # row 2232
    cmds.setAttr(shp + ".ignoreHwShader", 1)
    assert cmds.getAttr(shp + ".ignoreHwShader") is True                                           # row 2242
    cmds.HideObjectGeometry()
    assert cmds.toggle(b, q=True, geometry=True) is False                                          # row 2240
    s = cmds.sphere(n="ns")[0]
    cmds.select(s)
    cmds.CustomNURBSSmoothness()
    assert cmds.displaySmoothness(s, q=True, pointsWire=True) == [4]                               # row 2233
    cmds.displaySmoothness(divisionsU=2)
    assert cmds.displaySmoothness(s, q=True, divisionsU=True) == [2]                               # row 2234
    cmds.displayPref(displayAffected=False)
    assert cmds.displayPref(q=True, displayAffected=True) is False                                 # row 2239
    cmds.PlaybackSteppedPreview()
    assert cmds.playbackOptions(q=True, blockingAnim=True) is True                                 # row 2265
    cmds.PlaybackSteppedPreview()


def test_layers_and_attributes():
    _new()
    a = cmds.polyCube(n="box")[0]
    cmds.createDisplayLayer(a, name="L1", noRecurse=True)
    cmds.setAttr("L1.color", 13)
    assert cmds.getAttr(a + ".overrideColor") == 13                                                # row 2321
    rl = cmds.createRenderLayer(a, name="RL1")
    assert sorted(cmds.editRenderLayerMembers(rl, q=True, fullNames=False)) == ["box", "boxShape"]  # row 2337
    cmds.addAttr(a, ln="blendAmt", nn="Blend Amount", at="double", smn=0, smx=5, dv=1, k=True)
    assert cmds.attributeQuery("blendAmt", node=a, niceName=True) == "Blend Amount"                # row 2311
    assert cmds.attributeQuery("blendAmt", node=a, softMax=True) == [5.0]
    assert cmds.animLayer() == "animLayer1"                                                        # row 2327
