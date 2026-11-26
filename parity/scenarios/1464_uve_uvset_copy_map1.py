"""UV Editor > UV Sets > Copy UVs to UV Set > map1 (polyCopyUV into map1) from a planar second set."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/UV Sets/Copy UVs to UV Set/map1'], 'dump': ['uv_sets']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyUVSet(c, create=True, uvSet="uvSet1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="uvSet1")
cmds.polyPlanarProjection(c + ".f[*]", md="y")
cmds.polyCopyUV(c + ".f[*]", uvSetNameInput="uvSet1", uvSetName="map1")
cmds.polyUVSet(c, currentUVSet=True, uvSet="map1")
out_sets = cmds.polyUVSet(c, q=True, allUVSets=True)
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
