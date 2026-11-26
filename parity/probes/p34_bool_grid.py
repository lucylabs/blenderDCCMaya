"""Boolean face order of many tiny disjoint cubes (one mesh) against a far cube: order of the cube centres."""
from mhelp import *
from p29_bool_order import mesh
import itertools
def run(tag, centres, size=0.02, far=(50, 0, 0), op=1):
    new()
    cs = []
    for c in centres:
        k = cmds.polyCube(w=size, h=size, d=size)[0]; cmds.move(c[0], c[1], c[2], k); cs.append(k)
    a = cmds.polyUnite(cs, ch=0)[0] if len(cs) > 1 else cs[0]
    b = cmds.polyCube()[0]; cmds.move(far[0], far[1], far[2], b)
    res = cmds.polyCBoolOp(a, b, op=op, ch=1)[0]
    pts, faces = mesh(res)
    seq = []
    for f in faces:
        ctr = [sum(pts[v][i] for v in f) / len(f) for i in range(3)]
        j = min(range(len(centres) + 1), key=lambda j: sum((ctr[i] - (centres[j] if j < len(centres) else far)[i]) ** 2 for i in range(3)))
        seq.append(j)
    order = list(dict.fromkeys(seq))
    show(tag, dict(order=[('B' if j == len(centres) else list(centres[j])) for j in order], seq=seq))
if __name__ == "__main__":
    xs = [-2, -1.5, -1, -.5, .5, 1, 1.5, 2]
    run('x1d', [(x, 0, 0) for x in xs])
    run('y1d', [(0, x, 0) for x in xs])
    run('z1d', [(0, 0, x) for x in xs])
    run('xy2d', [(x, y, 0) for x in (-1, -.5, .5, 1) for y in (-1, -.5, .5, 1)])
    run('diag', [(1, -1, 0), (2, -1, 0), (1, -2, 0), (0.5, 0.25, 0.25), (0.25, 0.5, 0.25), (0.25, 0.25, 0.5), (3, -2.5, 0), (-2.5, 3, 0)])
