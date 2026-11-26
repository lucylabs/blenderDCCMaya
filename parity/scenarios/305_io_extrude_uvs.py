"""File interop: a plane with two faces extruded up (polyExtrudeFacet) and a planar UV projection."""
PARITY = {'import': ['fbx', 'obj', 'abc'], 'reexport': ['fbx', 'obj'], 'dump': ['normals']}

import maya.cmds as cmds

pl = cmds.polyPlane(w=4, h=4, sx=2, sy=2)[0]
cmds.polyExtrudeFacet(pl + ".f[0]", pl + ".f[3]", localTranslateZ=1)
cmds.polyPlanarProjection(pl + ".f[*]", mapDirection="y")
cmds.select(clear=True)
