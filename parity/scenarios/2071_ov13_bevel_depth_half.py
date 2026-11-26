"""Edit Mesh > Bevel (polyBevel3 -segments 3 -depth 0.5) on two cube edges."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bevel'], 'limit': "Maya's bevel edge numbering: the same 30 edges, three of the new ones (8 4), (12 16), (19 13) at ids 11-13 come in another order in the kit's bevel_numbering (ours (16 12), (13 19), (4 8)); -depth only moves points (the kit's order is the same at depth 1, 0.5, -0.5), the order comes from Maya's internal edge creation walk for two parallel beveled edges, not identified from this one sample"}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyBevel3(b + ".e[0]", b + ".e[1]", fraction=0.3, segments=3, depth=0.5)
