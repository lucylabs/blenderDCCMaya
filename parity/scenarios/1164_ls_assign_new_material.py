"""Lighting/Shading > Assign New Material > Phong on a selected sphere (shadingNode, shading group, sets -forceElement)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Lighting/Shading/Assign New Material/New Material...'], 'dump': ['materials']}

import maya.cmds as cmds

def assign(objs, mat):
    """What hyperShade -assign does (mayapy's hyperShade -assign leaves the shader unconnected): a shading group
    holding the objects."""
    sg = (cmds.listConnections(mat + ".outColor", type="shadingEngine") or [None])[0]
    if sg is None:
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=mat + "SG")
        cmds.connectAttr(mat + ".outColor", sg + ".surfaceShader")
    cmds.sets(objs, e=True, forceElement=sg)

s = cmds.polySphere(n="ball")[0]
m = cmds.shadingNode("phong", asShader=True)
assign(s, m)
out_sg = cmds.listConnections(cmds.listRelatives(s, shapes=True)[0], type="shadingEngine")
out_mat = cmds.ls(cmds.listConnections(out_sg[0] + ".surfaceShader"), materials=True)
