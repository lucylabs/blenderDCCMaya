"""Edit Mesh > Bevel options: mitering Uniform (1) and Patch (2) on the three edges at a cube corner, segments 2."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="uniform")[0]
b = cmds.polyCube(n="patch")[0]
cmds.move(3, 0, 0, b)
edges = cmds.ls(cmds.polyListComponentConversion(a + ".vtx[3]", fromVertex=True, toEdge=True), flatten=True)
cmds.polyBevel3([e.replace(a, a) for e in edges], fraction=0.4, offsetAsFraction=True, segments=2, mitering=1, ch=1)
cmds.polyBevel3([e.replace(a, b, 1) for e in edges], fraction=0.4, offsetAsFraction=True, segments=2, mitering=2,
                ch=1)
out_edges = edges
out_counts = [cmds.polyEvaluate(n, vertex=True, face=True) for n in (a, b)]
