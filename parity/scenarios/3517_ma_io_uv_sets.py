"""Maya ASCII: a cube with a second UV set (polyUVSet -copy to "lightmap") then a planar projection in it (scene of 317_io_uv_sets)"""
PARITY = {'dump': ['uv_sets'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyUVSet(cube, copy=True, uvSet="map1", newUVSet="lightmap")
cmds.polyUVSet(cube, currentUVSet=True, uvSet="lightmap")
cmds.polyPlanarProjection(cube + ".f[*]", mapDirection="z")
cmds.polyUVSet(cube, currentUVSet=True, uvSet="map1")
cmds.select(clear=True)
