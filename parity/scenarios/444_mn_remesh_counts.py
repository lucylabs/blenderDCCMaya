"""Mesh > Remesh (polyRemesh, defaults) on a cube: face count range and bounding box only."""
PARITY = {"limit": "counts, bounding box and the triangles themselves now match Maya (edges over maxEdgeLength 1 split in two until none is longer, probes/p56); only the face / edge numbering differs: Maya's remesher numbers its split points and triangles in its own internal traversal (diagonal midpoints first, then cube-edge midpoints, faces interleaved across the cube's sides), which Blender's bmesh subdivide can't reproduce", "tol": {"pos": 0.05}, "skip": ["uvs", "points"]}

import maya.cmds as cmds

c = cmds.polyCube(w=2, h=2, d=2, n="c")[0]
out_node = cmds.polyRemesh(c, ch=1)
out_faces_gt = cmds.polyEvaluate(c, face=True) > 6
out_bbox = cmds.exactWorldBoundingBox(c)
