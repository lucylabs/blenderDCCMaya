"""Boolean face order under a common translation / scale of both inputs (is the order position-keyed?)."""
from mhelp import *
from p31_bool_disjoint import run
def pair(dx, dy, dz, s=1.0, bx=.5, by=.5, bz=.5, sub=1):
    def a():
        c = cmds.polyCube(sx=sub, sy=sub, sz=sub)[0]; cmds.scale(s, s, s, c); cmds.move(dx, dy, dz, c); return c
    def b():
        c = cmds.polyCube()[0]; cmds.scale(s, s, s, c); cmds.move(dx + bx * s, dy + by * s, dz + bz * s, c); return c
    return a, b
for t in [(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10), (-10, 0, 0), (0.3, 0, 0), (100, 50, 20)]:
    run('far_t%s' % (t,), *pair(*t, bx=3, by=0, bz=0))
    run('far3_t%s' % (t,), *pair(*t, bx=3, by=0, bz=0, sub=3))
for s in (0.5, 2.0, 7.0):
    run('far_s%s' % s, *pair(0, 0, 0, s, bx=3, by=0, bz=0))
    run('far3_s%s' % s, *pair(0, 0, 0, s, bx=3, by=0, bz=0, sub=3))
