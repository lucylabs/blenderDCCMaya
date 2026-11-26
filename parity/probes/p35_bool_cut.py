"""Boolean face order of cut faces: per result face its source face, cut flag, centroid sum (result / original)."""
from mhelp import *
from p29_bool_order import mesh, plane
def run(tag, ma, mb, op=1):
    new(); a = ma(); b = mb()
    ins = [mesh(a), mesh(b)]
    res = cmds.polyCBoolOp(a, b, op=op, ch=1)[0]
    pts, faces = mesh(res)
    rows = []
    for fi, f in enumerate(faces):
        n, d = plane(pts, f)
        c = sum(sum(pts[v][i] for v in f) / len(f) for i in range(3))
        src = '?'
        oc = None
        for k, (ip, ifs) in enumerate(ins):
            for j, g in enumerate(ifs):
                m, e = plane(ip, g)
                if (abs((m - n).length()) < 1e-3 and abs(d - e) < 1e-3) or ((m + n).length() < 1e-3 and abs(d + e) < 1e-3):
                    # inside the original polygon?
                    cut = sorted(pts[v] for v in f) != sorted(ip[v] for v in g)
                    src = '%s%d%s' % ('AB'[k], j, '*' if cut else '')
                    oc = sum(sum(ip[v][i] for v in g) / len(g) for i in range(3))
        rows.append('%d %s c=%.4f o=%s nv=%d' % (fi, src, c, '%.4f' % oc if oc is not None else '-', len(f)))
    show(tag, rows)
def cube(x, y, z, w=1, h=1, d=1, sub=1):
    def m():
        c = cmds.polyCube(w=w, h=h, d=d, sx=sub, sy=sub, sz=sub)[0]; cmds.move(x, y, z, c); return c
    return m
if __name__ == "__main__":
    run('std', cube(0, 0, 0), cube(.5, .5, .5))
    run('std_t', cube(5, 5, 5), cube(5.5, 5.5, 5.5))
    run('std_tn', cube(-5, -5, -5), cube(-4.5, -4.5, -4.5))
    run('mix', cube(0, 0, 0), cube(.5, -.3, .2))
    run('mix_t', cube(5, 5, 5), cube(5.5, 4.7, 5.2))
    run('slabx', cube(0, 0, 0), cube(.8, 0, 0, w=1, h=.5, d=.5))
    run('slabx_t', cube(5, 5, 5), cube(5.8, 5, 5, w=1, h=.5, d=.5))
    run('slabx2', cube(0, 0, 0), cube(.8, .1, .05, w=1, h=.5, d=.5))
    run('slabx2_t', cube(5, 5, 5), cube(5.8, 5.1, 5.05, w=1, h=.5, d=.5))
