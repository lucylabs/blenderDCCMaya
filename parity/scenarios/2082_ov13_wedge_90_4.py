"""Edit Mesh > Wedge (polyWedgeFace -wedgeAngle 90 -divisions 4) of the top face around one of its edges."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Wedge'], 'limit': "Maya's polyWedgeFace edge numbering depends on which edge of the face is the hinge: with -edge 2 (49_wedge, passes) Maya lists arc chain, arc chain, connectors, radials; with -edge 1 the first radial fan comes right after the first arc chain (ids 16-19: 3-8 .. 3-11). Same 32 edges and faces; two samples give no rule for the walk order"}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyWedgeFace(b + ".f[1]", wedgeAngle=90, divisions=4, edge=[1])
