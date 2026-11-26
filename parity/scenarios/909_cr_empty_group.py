"""Create > Empty Group (group -empty) twice: null1, null2 at the origin."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Create/Empty Group']}

import maya.cmds as cmds

out_a = cmds.group(empty=True)
out_b = cmds.group(empty=True)
