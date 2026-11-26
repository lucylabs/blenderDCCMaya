"""Maya ASCII: a bent 4-joint chain (joint -p, orientJoint xyz) with no skin: positions and jointOrient (scene of 312_io_joint_orient)"""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cmds.select(clear=True)
j = [cmds.joint(p=p) for p in ((0, 0, 0), (2, 1, 0), (4, 1, 1), (5, 3, 1))]
cmds.joint(j[0], e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)
cmds.select(clear=True)
