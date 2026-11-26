"""Mesh Display > Assign New Set (AssignNewSet: a vertex bake set) to a selected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Assign New Set']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
cmds.select(b)
mel.eval("AssignNewSet")
out_bs = cmds.ls(type="bakeSet")
out_type = [cmds.nodeType(n) for n in out_bs]
out_mem = sorted(cmds.sets(out_bs[0], q=True) or [])
