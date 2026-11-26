"""Effective sort key of UNCUT n-gons / triangles (far from the cutter) among ruler cubes: key / centroid sum."""
from mhelp import *
from p38_bool_ruler_nv import run
if __name__ == "__main__":
    rul = [round(i * 0.05, 3) for i in range(-60, 161)]
    def far(make, x, y, z):
        def m():
            c = make(); cmds.move(x, y, z, c); return c
        return m
    run('cyl_far', far(lambda: cmds.polyCylinder(r=.3, h=.4, sx=8)[0], 1.0, 0.6, 0.2), rul)
    run('tri_far', far(lambda: cmds.polyPyramid(w=.5)[0], 1.0, 0.5, 0.3), rul)
    run('cyl_cut', far(lambda: cmds.polyCylinder(r=.3, h=1.5, sx=8)[0], .5, .1, .2), rul)
