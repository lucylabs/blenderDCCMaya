"""Boolean face order with subdivided inputs: uncut faces' original indices in result order."""
from mhelp import *
from p29_bool_order import run, moved, cube
import re
def summary(tag, ma, mb, op=1):
    pts, faces = run(tag, ma, mb, op)
for op in (1, 2):
    summary('sub_corner_op%d' % op, lambda: cmds.polyCube(sx=3, sy=3, sz=3)[0], moved(.5, .5, .5, w=.4, h=.4, d=.4), op)
    summary('sub_small_op%d' % op, lambda: cmds.polyCube(sx=3, sy=3, sz=3)[0], moved(.55, 0, 0, w=.4, h=.2, d=.2), op)
    summary('plane_op%d' % op, lambda: cmds.polyCube(w=3, h=.2, d=3, sx=3, sz=3)[0], moved(0.1, 0, 0.1, w=.4, h=1, d=.4), op)
