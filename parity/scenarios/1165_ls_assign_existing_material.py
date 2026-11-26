"""Lighting/Shading > Assign Existing Material > lambert1 on a cube that had a blinn."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Lighting/Shading/Assign Existing Material'], 'dump': ['materials']}

import maya.cmds as cmds

def assign(objs, mat):
    """What hyperShade -assign does (mayapy's hyperShade -assign leaves the shader unconnected): a shading group
    holding the objects."""
    sg = (cmds.listConnections(mat + ".outColor", type="shadingEngine") or [None])[0]
    if sg is None:
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=mat + "SG")
        cmds.connectAttr(mat + ".outColor", sg + ".surfaceShader")
    cmds.sets(objs, e=True, forceElement=sg)

c = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("blinn", asShader=True)
assign(c, m)
cmds.sets(c, e=True, forceElement="initialShadingGroup")
out_sg = cmds.listConnections(cmds.listRelatives(c, shapes=True)[0], type="shadingEngine")
