"""Modify > Convert > Subdiv to NURBS (SubdivToNURBS, default options) of a subdiv cube."""
PARITY = {'limit': "Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node (polyToSubdiv); the kit can't make subdiv nodes", 'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Convert/Subdiv to NURBS']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
sd = cmds.polyToSubdiv(b, n="sub")[0]
cmds.select(sd)
mel.eval("SubdivToNURBS")
out_sd = sorted(cmds.ls(type="subdiv"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_ns = len(cmds.ls(type="nurbsSurface"))
