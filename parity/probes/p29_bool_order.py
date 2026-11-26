"""Boolean (polyCBoolOp) face order: each result face -> (input, original face, cut?, normal, start corner)."""
from mhelp import *

def mesh(name):
    f = om.MFnMesh(om.MSelectionList().add(name).getDagPath(0))
    pts = [tuple(round(c, 5) for c in (p.x, p.y, p.z)) for p in f.getPoints(om.MSpace.kWorld)]
    faces = [list(f.getPolygonVertices(i)) for i in range(f.numPolygons)]
    return pts, faces

def plane(pts, face):
    import math
    a, b, c = [om.MVector(*pts[i]) for i in face[:3]]
    n = om.MVector(0, 0, 0)
    for i in range(len(face)):
        p, q = om.MVector(*pts[face[i]]), om.MVector(*pts[face[(i + 1) % len(face)]])
        n += om.MVector((p.y - q.y) * (p.z + q.z), (p.z - q.z) * (p.x + q.x), (p.x - q.x) * (p.y + q.y))
    n.normalize()
    return n, n * a

def run(tag, make_a, make_b, op=1, verbose=True):
    new()
    a = make_a(); b = make_b()
    ins = []
    for o in (a, b):
        pts, faces = mesh(o)
        ins.append((pts, faces))
    res = cmds.polyCBoolOp(a, b, op=op, ch=1)[0]
    pts, faces = mesh(res)
    rows = []
    for fi, f in enumerate(faces):
        n, d = plane(pts, f)
        src = []
        for k, (ip, ifs) in enumerate(ins):
            for j, g in enumerate(ifs):
                m, e = plane(ip, g)
                if (m - n).length() < 1e-3 and abs(d - e) < 1e-3:
                    cut = sorted(pts[v] for v in f) != sorted(ip[v] for v in g)
                    src.append('%s%d%s' % ('AB'[k], j, '*' if cut else ''))
        lex = min(range(len(f)), key=lambda i: pts[f[i]])
        rows.append('%d:%s n=(%.2f,%.2f,%.2f) lex0=%s nv=%d' % (fi, '/'.join(src), n.x, n.y, n.z, lex == 0, len(f)))
    show(tag, dict(rows=rows, nf=len(faces)))
    return pts, faces

cube = lambda **k: (lambda c: c)(cmds.polyCube(**k)[0])
def moved(x, y, z, **k):
    def m():
        c = cmds.polyCube(**k)[0]; cmds.move(x, y, z, c); return c
    return m
def rot(rx, ry, rz, x=0, y=0, z=0, **k):
    def m():
        c = cmds.polyCube(**k)[0]; cmds.rotate(rx, ry, rz, c); cmds.move(x, y, z, c); return c
    return m

if __name__ == "__main__":
  for op in (1, 2, 3):
    run('std_op%d' % op, cube, moved(.5, .5, .5), op)
    run('neg_op%d' % op, cube, moved(-.5, -.5, -.5), op)
    run('mix_op%d' % op, cube, moved(.5, -.3, .2), op)
    run('rot_op%d' % op, cube, rot(10, 20, 30, .4, .3, .2), op)
    run('swap_op%d' % op, moved(.5, .5, .5), cube, op)
    run('x_op%d' % op, cube, moved(.6, 0.1, 0.1), op)
