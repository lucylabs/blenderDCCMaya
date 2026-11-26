"""File interop: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient."""
PARITY = {'import': ['fbx'], 'reexport': ['fbx']}

import maya.cmds as cmds

cmds.select(clear=True)
j = [cmds.joint(p=p) for p in ((0, 0, 0), (2, 1, 0), (4, 1, 1), (5, 3, 1))]
cmds.joint(j[0], e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)
cmds.select(clear=True)
