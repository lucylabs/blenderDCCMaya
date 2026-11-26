"""Hypershade > Edit > Select Objects with Materials (hyperShade -objects) for a blinn on two of three cubes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Select Objects with Materials']}

import maya.cmds as cmds

def assign(objs, mat):
    """What hyperShade -assign does (mayapy's hyperShade -assign leaves the shader unconnected): a shading group
    holding the objects."""
    sg = (cmds.listConnections(mat + ".outColor", type="shadingEngine") or [None])[0]
    if sg is None:
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=mat + "SG")
        cmds.connectAttr(mat + ".outColor", sg + ".surfaceShader")
    cmds.sets(objs, e=True, forceElement=sg)

cubes = [cmds.polyCube(n="box%d" % i)[0] for i in range(3)]
m = cmds.shadingNode("blinn", asShader=True)
assign([cubes[0], cubes[2]], m)
cmds.select(clear=True)
cmds.hyperShade(objects=m)
out_sel = sorted(cmds.ls(sl=True))
