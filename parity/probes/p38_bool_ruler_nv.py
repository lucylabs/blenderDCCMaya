"""Effective sort key of cut faces vs their vertex count: rank among ruler cubes (step 0.05); key / centroid sum."""
from mhelp import *
from p29_bool_order import mesh, plane
def run(tag, make_b, rulers, op=1, size=0.002, rot=None):
    new()
    a = cmds.polyCube()[0]
    b = make_b()
    rs = []
    for k in rulers:
        r = cmds.polyCube(w=size, h=size, d=size)[0]; cmds.move(20 + k, -20, 0, r); rs.append(r)
    b = cmds.polyUnite([b] + rs, ch=0)[0]
    res = cmds.polyCBoolOp(a, b, op=op, ch=1)[0]
    pts, faces = mesh(res)
    last = None
    out = []
    pend = []
    for f in faces:
        ctr = [sum(pts[v][i] for v in f) / len(f) for i in range(3)]
        if ctr[1] < -10:
            k = ctr[0] - 20 + ctr[1] + 20 + ctr[2]
            for p in pend:
                out.append('n%d c=%.4f key in (%s, %.3f) ratio~%.3f' % (p[0], p[1], '%.3f' % last if last is not None else '-', k,
                                                                     ((last if last is not None else k) + k) / 2 / p[1] if p[1] else 0))
            pend = []
            last = k
            continue
        pend.append((len(f), sum(ctr)))
    show(tag, out)
if __name__ == "__main__":
    rul = [round(i * 0.05, 3) for i in range(-60, 161)]
    def cub(x, y, z, rx=0, ry=0, rz=0, w=1, h=1, d=1):
        def m():
            c = cmds.polyCube(w=w, h=h, d=d)[0]; cmds.rotate(rx, ry, rz, c); cmds.move(x, y, z, c); return c
        return m
    run('t0.5', cub(.5, .5, .5), rul)
    run('rot45', cub(.6, .6, .3, 0, 0, 45), rul)
    run('rot_corner', cub(.7, .7, .7, 35, 45, 0), rul)
    run('slab', cub(.8, .1, .05, w=1, h=.5, d=.5), rul)
    run('through', cub(.1, .2, .3, w=2, h=.3, d=.3), rul)
