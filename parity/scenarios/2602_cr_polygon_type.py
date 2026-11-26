"""Create > Polygon Type (CreatePolygonType, default options): a type node and its mesh."""
PARITY = {'limit': "Maya's Type node tessellates its own bundled font outline ('3D Type': 1315 vertices / 1062 faces with bevel caps); Blender's text engine has other fonts and curve tessellation, so the mesh can't match", 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Create/Polygon Type']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreatePolygonType")
out_type = cmds.ls(type="type")
out_text = [cmds.getAttr(n + ".textInput") for n in out_type]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
