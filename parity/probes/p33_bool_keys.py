"""Boolean face order vs per-face geometry: centroid, bbox, start vertex of each result face (for key fitting)."""
from mhelp import *
from p29_bool_order import mesh
import json
def run(tag, ma, mb, op=1):
    new(); a = ma(); b = mb()
    res = cmds.polyCBoolOp(a, b, op=op, ch=1)[0]
    pts, faces = mesh(res)
    show(tag, dict(pts=pts, faces=faces))
def cube(x, y, z, s=1, sub=1, w=1, h=1, d=1):
    def m():
        c = cmds.polyCube(sx=sub, sy=sub, sz=sub, w=w, h=h, d=d)[0]; cmds.scale(s, s, s, c); cmds.move(x, y, z, c); return c
    return m
if __name__ == "__main__":
    run('far3', cube(0, 0, 0, sub=3), cube(3, 0, 0))
    run('far3_t10', cube(10, 0, 0, sub=3), cube(13, 0, 0))
    run('far3_t03', cube(.3, 0, 0, sub=3), cube(3.3, 0, 0))
    run('far3_ty', cube(0, 10, 0, sub=3), cube(3, 10, 0))
    run('far3_tm10', cube(-10, 0, 0, sub=3), cube(-7, 0, 0))
    run('far5', cube(0, 0, 0, sub=5), cube(3, 0, 0))
    run('std', cube(0, 0, 0), cube(.5, .5, .5))
    run('std_op2', cube(0, 0, 0), cube(.5, .5, .5), 2)
    run('std_op3', cube(0, 0, 0), cube(.5, .5, .5), 3)
    run('mix', cube(0, 0, 0), cube(.5, -.3, .2))
    run('door', cube(0, 1.5, 0, w=6, h=3, d=.3), cube(1, 1, 0, w=1, h=2.2, d=1), 2)
