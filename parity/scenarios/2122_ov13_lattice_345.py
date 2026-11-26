"""Deform > Lattice (lattice -divisions 3 4 5 -ldv 3 3 3 -objectCentered) of a cube, one point moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Lattice'], 'limit': "Maya's lattice -ldivisions (local divisions 3 3 3 on a 3 x 4 x 5 lattice) is not modelled: the kit's ffd is the global Bernstein sum (right for the default ldv 2 2 2, every other lattice row passes); here the vertex at the moved point [1][3][2]'s rest place follows 0.25 of the move in Maya, 0.1875 = 0.5 x 1 x 0.375 (degree 4 in U) in the kit; one sample doesn't fix Maya's local basis (0.5 x 1 x 0.5 or 2/3 x 1 x 0.375 both fit)"}

import maya.cmds as cmds

b = cmds.polyCube(w=2, h=4, d=2, sx=2, sy=4, sz=2, n="box")[0]
ffd, lat, base = cmds.lattice(b, divisions=(3, 4, 5), ldv=(3, 3, 3), objectCentered=True)
cmds.move(1, 0, 0, lat + ".pt[1][3][2]", r=True)
