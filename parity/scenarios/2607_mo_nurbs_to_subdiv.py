"""Modify > Convert > NURBS to Subdiv (CreateSubdivSurface, default options) of a NURBS sphere."""
PARITY = {'limit': "Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node; the kit can't make or list subdiv nodes", 'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Convert/NURBS to Subdiv']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ns")[0]
cmds.select(s)
mel.eval("CreateSubdivSurface")
out_sd = sorted(cmds.ls(type="subdiv"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
