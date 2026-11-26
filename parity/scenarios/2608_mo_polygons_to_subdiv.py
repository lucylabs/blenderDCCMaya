"""Modify > Convert > Polygons to Subdiv (CreateSubdivSurfacePoly, default options) of a cube."""
PARITY = {'limit': "Blender has no subdivision-surface shape type like Maya's (deprecated) hierarchical subdiv node; the kit can't make or list subdiv nodes", 'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Convert/Polygons to Subdiv']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box")[0]
cmds.select(b)
mel.eval("CreateSubdivSurfacePoly")
out_sd = sorted(cmds.ls(type="subdiv"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
