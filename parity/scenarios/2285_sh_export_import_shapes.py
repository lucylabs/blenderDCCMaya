"""Shape Editor > File > Export Shapes / Import Shapes (blendShape -export, -ip) after removing the target."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Shape Editor/File/Export Shapes', 'Shape Editor/File/Import Shapes'], 'dump': ['blendshape']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
base = cmds.polyCube(n="base")[0]
t = cmds.duplicate(base, n="tgt")[0]
cmds.move(0, 1, 0, t + ".vtx[2:3]", r=True)
bs = cmds.blendShape(t, base, n="bs1")[0]
cmds.delete(t)
P = os.path.join(D, "sh_exp.shp")
cmds.blendShape(bs, e=True, export=P)
cmds.delete(bs)
bs2 = cmds.blendShape(base, n="bs2")[0]
cmds.blendShape(bs2, e=True, ip=P)
cmds.setAttr(bs2 + ".weight[0]", 1)
out_alias = cmds.aliasAttr(bs2, q=True)
out_p = cmds.pointPosition(base + ".vtx[2]")
