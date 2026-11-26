"""Modify > Convert > Fluid to Polygons (FluidsToPolygons) of a selected 3D container after emitting 5 frames."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Modify/Convert/Fluid to Polygons'], 'limit': "Maya's mesh is the isosurface of the density its fluid solver emitted over 5 frames (28 points); the kit's fluid containers hold no density (Blender's fluid needs a domain mesh and a bake), so polySurface1 has no points"}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainerEmitter")
f = cmds.listRelatives(cmds.ls(type="fluidShape")[0], parent=True)[0]
for t in range(1, 6):
    cmds.currentTime(t)
cmds.select(f)
mel.eval("FluidsToPolygons")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted(cmds.ls(type="mesh"))
