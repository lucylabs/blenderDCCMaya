"""Edit > LOD (Level of Detail) > Generate LOD Meshes (LODGenerateMeshes, default options) of a 20x20 sphere."""
PARITY = {'limit': "Maya names both LOD copies ball (LOD_0|ball, LOD_1|ball); Blender object names are unique (ball1), so the transforms and shapes can't pair. The reduced level's counts also differ (Maya 242 vertices / 260 faces, the kit's polyReduce 255 / 340: Maya's reduction algorithm, as in the polyReduce rows)", 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Edit/LOD (Level of Detail)/Generate LOD Meshes']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball", sx=20, sy=20)[0]
cmds.select(s)
mel.eval("LODGenerateMeshes")
out_lod = cmds.ls(type="lodGroup")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_m = sorted((m, cmds.polyEvaluate(m, vertex=True), cmds.polyEvaluate(m, face=True)) for m in cmds.ls(type="mesh", noIntermediate=True))
