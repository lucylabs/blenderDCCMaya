"""Modify > Freeze Transformations (makeIdentity -apply -scale -preserveNormals) of a mirrored cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Freeze Transformations'], 'dump': ['normals']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.scale(-1, 1, 1, b)
cmds.makeIdentity(b, apply=True, scale=True, preserveNormals=True)
out_s = cmds.getAttr(b + ".scale")
out_op = cmds.getAttr(shp + ".opposite")
