"""Parity round 9, dynamics (parity scenarios 1686-1729): fields, legacy rigid bodies, particles / nParticles, nCloth,
Select / Delete All by Type. Values from Maya 2027.3."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def test_fields_have_maya_names_and_defaults():
    _new()
    for cmd, kind, mag, att in (("Air", "WIND", 4.0, 1.0), ("Drag", "DRAG", 0.05, 1.0),
                                ("Gravity", "WIND", 9.8, 0.0), ("Vortex", "VORTEX", 5.0, 1.0)):
        cmds.select(clear=True)
        getattr(cmds, cmd)()
        f = cmds.ls(sl=True)[0]
        assert f == cmd.lower() + "Field1"
        assert cmds.nodeType(f) == cmd.lower() + "Field"
        assert abs(cmds.getAttr(f + ".magnitude") - mag) < 1e-6
        assert abs(cmds.getAttr(f + ".attenuation") - att) < 1e-6
        assert bpy.data.objects[f].field.type == kind
    cmds.setAttr("airField1.magnitude", 7)
    assert abs(bpy.data.objects["airField1"].field.strength - 7) < 1e-6
    assert abs(bpy.data.objects["gravityField1"].field.strength + 9.8) < 1e-6      # Maya -Y = Blender -Z


def test_rigid_bodies_constraints_and_keys():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polyCube(n="boxB")[0]
    cmds.move(0, 3, 0, b)
    cmds.select(a, b)
    cmds.CreateActiveRigidBody()
    assert cmds.ls(type="rigidBody") == ["rigidBody1", "rigidBody2"]
    assert cmds.ls(type="rigidSolver") == ["rigidSolver"]
    assert cmds.getAttr("rigidBody1.active") is True
    cmds.select(a, b)
    cmds.CreatePinConstraint()
    c = cmds.ls(type="rigidConstraint")
    assert c == ["rigidPinConstraint1"] and cmds.getAttr(c[0] + ".constraintType") == 1
    assert bpy.data.objects[c[0]].rigid_body_constraint.type == 'POINT'
    cmds.currentTime(5)
    cmds.select(b)
    cmds.SetPassiveKey()
    assert cmds.keyframe("rigidBody2.active", q=True, valueChange=True) == [0.0]
    assert cmds.keyframe("rigidBody2.active", q=True, timeChange=True) == [5.0]
    cmds.DeleteAllRigidBodies()
    assert cmds.ls(type="rigidBody") == []


def test_particles_ncloth_and_delete_by_type():
    _new()
    cmds.polyCube(n="box")
    pa = cmds.particle(p=[(0, 0, 0), (1, 0, 0), (0, 1, 0)], n="parts")
    assert pa == ["parts", "partsShape"] and cmds.particle("parts", q=True, count=True) == 3
    assert cmds.nodeType("partsShape") == "particle"
    cmds.nParticle(p=[(0, 0, 0)], n="nparts")
    assert cmds.ls(type="nucleus") == ["nucleus1"]
    pl = cmds.polyPlane(n="cloth", sx=4, sy=4)[0]
    cmds.select(pl)
    cmds.createNCloth(0)
    # Maya lists the cloth's input shape too, an intermediate object (parity 2400)
    assert sorted(cmds.listRelatives("cloth", shapes=True)) == ["clothShape", "outputCloth1"]
    cmds.select("box")
    cmds.makeCollideNCloth()
    assert cmds.ls(sl=True) == ["nRigidShape1"]
    got = sorted(cmds.ls(type="particle"))
    assert got == ["nClothShape1", "nRigidShape1", "npartsShape", "partsShape"], got
    cmds.select(clear=True)
    cmds.SelectAllNCloths()
    assert cmds.ls(sl=True) == ["nCloth1"]
    cmds.DeleteAllNCloths()
    assert cmds.listRelatives("cloth", shapes=True) == ["clothShape"]
    assert not bpy.data.objects["cloth"].modifiers
    cmds.DeleteAllParticles()
    assert not cmds.objExists("parts")
    cmds.DeleteAllNParticles()
    assert cmds.objExists("nparts") and cmds.listRelatives("nparts", shapes=True) is None
