"""Create > NURBS Primitives > Plane / Square with the option windows' degrees 2, 5 and 7 (nurbsPlane -d, nurbsSquare
-d): CV positions (the nurbs dump) of evenly parameterised degree 2 / 5 / 7 grids and curves."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'dump': ['nurbs']}

import maya.cmds as cmds

p2 = cmds.nurbsPlane(n="planeD2", ax=(0, 1, 0), w=4, lr=0.5, d=2, u=2, v=1, ch=True)[0]
p5 = cmds.nurbsPlane(n="planeD5", ax=(0, 1, 0), w=2, lr=1, d=5, u=1, v=2, ch=True)[0]
p7 = cmds.nurbsPlane(n="planeD7", ax=(0, 1, 0), w=2, lr=1, d=7, u=1, v=1, ch=True)[0]
cmds.move(5, 0, 0, p5)
cmds.move(-5, 0, 0, p7)
sq = cmds.nurbsSquare(n="sqD5", nr=(0, 1, 0), sl1=2, sl2=2, sps=2, d=5, ch=True)[0]
