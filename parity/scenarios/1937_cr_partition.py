"""Create > Sets > Partition (CreatePartition, defaults: an empty partition)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Create/Sets/Partition']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
s1 = cmds.sets(b, n="set1")
cmds.select(clear=True)
mel.eval("CreatePartition")
out_p = [p for p in cmds.ls(type="partition") if p not in ("characterPartition", "renderPartition")]
out_sets = cmds.partition(out_p[0], q=True) or []
