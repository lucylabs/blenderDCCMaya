"""Parity round 15a (parity scenarios 2618-2623, 2647-2665): Paint Effects strokes, brushes, line modifiers, toon
outlines, Display > Hide / Show > Strokes. Values from Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _transforms():
    return sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))


def _stroke(name="path", z=0):
    c = cmds.curve(n=name, d=3, p=[(0, 0, z), (1, 1, z), (2, 0, z), (3, 1, z)])
    cmds.select(c)
    cmds.AttachBrushToCurves()
    return c


def test_attach_brush_and_connections():
    _new()
    _stroke()
    assert cmds.ls(type="stroke") == ["strokeShape1"]                                            # row 2647
    assert cmds.ls(type="brush") == ["defaultBrush", "defaultBrush1"]
    assert _transforms() == ["path", "stroke1"]
    assert cmds.ls(sl=True) == ["stroke1"]
    assert cmds.listConnections("strokeShape1.brush") == ["defaultBrush1"]
    assert cmds.getAttr("defaultBrush1.brushWidth") == 0.05                                     # row 2650
    assert cmds.listConnections("defaultBrush1", source=True, destination=False) == ["time1"]
    assert cmds.listConnections("strokeShape1", type="nurbsCurve", shapes=True) == ["curveShape1"]
    assert cmds.listConnections("curveShape1", source=False, destination=True) == ["stroke1"]
    cmds.select("stroke1")
    cmds.PfxFlipTubeDir()
    assert cmds.getAttr("defaultBrush1.tubeDirection") == 0                                     # row 2649
    cmds.setAttr("defaultBrush1.brushWidth", 0.2)
    assert cmds.getAttr("defaultBrush1.brushWidth") == 0.2
    cmds.ApplySettingsToSelectedStroke()
    assert cmds.getAttr("defaultBrush1.brushWidth") == 0.05


def test_brush_sharing_collide_controls():
    _new()
    _stroke()
    _stroke("path2", 2)
    cmds.select("stroke1", "stroke2")
    cmds.RemoveBrushSharing()                                                                   # row 2652
    assert sorted(cmds.listConnections(s + ".brush")[0] for s in cmds.ls(type="stroke")) == [
        "defaultBrush1", "defaultBrush2"]
    s = cmds.polySphere(n="ball")[0]
    cmds.select("stroke1", s)
    cmds.PfxMakeCollide()                                                                       # row 2648
    assert cmds.listConnections("strokeShape1", source=True, destination=False, type="mesh",
                                shapes=True) == ["ballShape"]
    k = cmds.curve(n="ctlA", d=1, p=[(0, 2, 0), (3, 2, 0)])
    cmds.select("stroke1", k)
    cmds.SetStrokeControlCurves()                                                               # row 2659
    assert sorted(cmds.listConnections("strokeShape1", source=True, destination=False, type="nurbsCurve",
                                       shapes=True)) == ["curveShape1", "curveShape3"]
    cmds.select("stroke1")
    cmds.MakeBrushSpring()                                                                      # row 2656
    assert sorted(cmds.listConnections("defaultBrush1", source=True, destination=False)) == [
        "expression1", "expression1", "expression1", "time1"]


def test_line_modifier_and_hide():
    _new()
    cmds.select(clear=True)
    cmds.CreateLineModifier()                                                                   # row 2662
    assert cmds.ls(type="lineModifier") == []
    _stroke()
    cmds.CreateLineModifier()                                                                   # row 2653
    assert cmds.ls(sl=True) == ["lineModifierShape1"]
    s = cmds.polySphere(n="ball")[0]
    cmds.select("lineModifier1", s)
    cmds.PfxSetLineModifierObject()                                                             # row 2654
    assert cmds.listConnections("lineModifierShape1", source=True, destination=False, shapes=True) == ["ballShape"]
    cmds.select("stroke1")
    cmds.HideStrokePathCurves()                                                                 # row 2620
    assert cmds.getAttr("path.visibility") is False or cmds.getAttr("path.visibility") == 0
    assert cmds.ls(sl=True) == ["stroke1"]
    cmds.HideStrokes()                                                                          # row 2618
    assert not cmds.getAttr("stroke1.visibility")
    assert cmds.ls(sl=True) == []
    cmds.SelectAllStrokes()
    assert cmds.ls(sl=True) == ["stroke1"]
    cmds.DeleteAllStrokes()
    assert cmds.ls(type="stroke") == []


def test_toon_outline():
    _new()
    b = cmds.polySphere(n="ball")[0]
    cmds.select(b)
    cmds.AssignNewPfxToon()                                                                     # row 2663
    assert cmds.ls(type="pfxToon") == ["pfxToonShape1"]
    assert cmds.ls(sl=True) == ["pfxToonShape1"]
    assert cmds.listConnections("pfxToonShape1", type="mesh", shapes=True) == ["ballShape"]
    cmds.select("pfxToon1")
    cmds.ConvertPaintEffectsToPoly()                                                            # row 2665
    assert _transforms() == ["Main", "MeshGroup", "ball", "pfxToon1"]
    assert cmds.ls(sl=True) == ["MainShape"]
