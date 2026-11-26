"""File interop: a moved / rotated / scaled cube, Maya File > Export (FBX, OBJ, Alembic) -> kit File > Import; kit File > Export -> Maya."""
PARITY = {'import': ['fbx', 'obj', 'abc'], 'reexport': ['fbx', 'obj', 'abc'], 'dump': ['normals']}

import maya.cmds as cmds

cube = cmds.polyCube(w=2, h=1, d=3)[0]
cmds.move(3, 2, -1, cube)
cmds.rotate(20, 35, 10, cube)
cmds.scale(1, 1.5, 0.5, cube)
