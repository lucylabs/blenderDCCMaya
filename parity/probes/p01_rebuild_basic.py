from mhelp import *
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
def rb(pts, din=3, tag="", knots=None, **kw):
    new()
    if knots: c = cmds.curve(d=din, p=pts, k=knots, n='c')
    else: c = cmds.curve(d=din, p=pts, n='c')
    cmds.rebuildCurve(c, rpo=True, **kw)
    show(tag, crv(c))
# a: uneven straight cubic, single span
rb([(0,0,0),(1,0,0),(5,0,0),(6,0,0)], tag='a_line_s1', rt=0, s=1, d=3, kr=0)
rb([(0,0,0),(1,0,0),(5,0,0),(6,0,0)], tag='a_line_s2', rt=0, s=2, d=3, kr=0)
rb([(0,0,0),(1,0,0),(5,0,0),(6,0,0)], tag='a_line_s3', rt=0, s=3, d=3, kr=0)
# b: tolerance dependence
for tol in (0.1, 0.01, 0.0001):
    rb(P, tag='b_tol%g' % tol, rt=0, s=4, d=3, kr=0, tol=tol)
# c: same-structure
rb(P, tag='c_s2', rt=0, s=2, d=3, kr=0)
rb(P, tag='c_s1', rt=0, s=1, d=3, kr=0)
rb(P, tag='c_s8', rt=0, s=8, d=3, kr=0)
rb(P, tag='c_s4_kr1', rt=0, s=4, d=3, kr=1)
rb(P, tag='c_s4_kr2', rt=0, s=4, d=3, kr=2)
# d: keepTangents / keepEndPoints
rb(P, tag='d_kt1', rt=0, s=4, d=3, kr=0, kt=1)
rb(P, tag='d_kep0', rt=0, s=4, d=3, kr=0, kep=0)
# e: linear input
rb(P, din=1, tag='e_lin_s4', rt=0, s=4, d=3, kr=0)
