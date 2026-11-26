"""Maya ASCII: a bevelled cube (polyBevel3 on all edges, 2 segments) with its UVs and normals (scene of 303_io_bevel_uv)"""
PARITY = {'limit': "Maya's 2-segment polyBevel3 UVs: it gives almost every bevel face its own UVs (132 UVs for 144 face corners, the kit 60) placed by an interpolation across the old face that shifts the corners off the strip lines (face 0: (0.3607, 0.9549), (0.3327, 0.7451)); the 1-segment strip-end UVs match (round 7), the multi-segment rule is not identified. Points and normals match (the @fbx / @obj / @abc rows pass)", 'dump': ['normals'], 'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cube = cmds.polyCube(w=2, h=2, d=2)[0]
cmds.polyBevel3(cube + ".e[0:11]", fraction=0.3, segments=2)
cmds.move(0, 1, 0, cube)
cmds.select(clear=True)
