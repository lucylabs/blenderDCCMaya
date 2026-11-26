"""Hypershade > Edit > Delete Unused Nodes (MLdeleteUnused): an assigned blinn stays, an unassigned phong with a checker goes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Edit/Delete Unused Nodes']}

import maya.cmds as cmds

def assign(objs, mat):
    """What hyperShade -assign does (mayapy's hyperShade -assign leaves the shader unconnected): a shading group
    holding the objects."""
    sg = (cmds.listConnections(mat + ".outColor", type="shadingEngine") or [None])[0]
    if sg is None:
        sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n=mat + "SG")
        cmds.connectAttr(mat + ".outColor", sg + ".surfaceShader")
    cmds.sets(objs, e=True, forceElement=sg)
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
m = cmds.shadingNode("blinn", asShader=True)
assign(c, m)
p = cmds.shadingNode("phong", asShader=True)
t = cmds.shadingNode("checker", asTexture=True)
cmds.connectAttr(t + ".outColor", p + ".color")
mel.eval("MLdeleteUnused")
out_mats = sorted(cmds.ls(materials=True))
out_tex = sorted(cmds.ls(textures=True))
