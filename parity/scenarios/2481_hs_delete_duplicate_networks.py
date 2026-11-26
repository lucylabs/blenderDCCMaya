"""Hypershade > Edit > Delete Duplicate Shading Networks (HypershadeDeleteDuplicateShadingNetworks) of two identical lamberts."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete Duplicate Shading Networks'], 'dump': ['materials']}

import maya.cmds as cmds
import maya.mel as mel

out_x = []
for i, nm in enumerate(("boxA", "boxB")):
    o = cmds.polyCube(n=nm)[0]
    cmds.move(i * 2, 0, 0, o)
    m = cmds.shadingNode("lambert", asShader=True, n="mat%d" % i)
    cmds.setAttr(m + ".color", 1, 0, 0, type="double3")
    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="mat%dSG" % i)
    cmds.connectAttr(m + ".outColor", sg + ".surfaceShader")
    cmds.sets(o, e=True, forceElement=sg)
mel.eval("HypershadeDeleteDuplicateShadingNetworks")
out_mat = sorted(cmds.ls(materials=True))
out_sg = sorted(cmds.listConnections(cmds.listRelatives(o, shapes=True)[0], type="shadingEngine")[0] for o in ("boxA", "boxB"))
