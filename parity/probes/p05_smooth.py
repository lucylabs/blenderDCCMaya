from mhelp import *
ZZ = [(0, 0, 0), (1, 2, 0), (2, -2, 0), (3, 2, 0), (4, -2, 0), (5, 2, 0), (6, 0, 0)]
def sm(tag, pts, sel='[*]', d=3, **kw):
    new(); c = cmds.curve(d=d, p=pts, n='z')
    try:
        cmds.smoothCurve(c + '.cv' + sel, rpo=True, **kw); show(tag, crv(c))
    except Exception as e: print(tag, 'FAILED', e)
for s in (0, 0.5, 1, 2, 3, 5, 10, 20, 100):
    sm('zz_s%g' % s, ZZ, s=s)
sm('zz_cv3', ZZ, '[3]', s=10)
sm('zz_cv2', ZZ, '[2]', s=1)
sm('zz_cv1_5', ZZ, '[1:5]', s=1)
sm('bump_s1', [(0,0,0),(1,0,0),(2,0,0),(3,1,0),(4,0,0),(5,0,0),(6,0,0)], s=1)
sm('bump_s2', [(0,0,0),(1,0,0),(2,0,0),(3,1,0),(4,0,0),(5,0,0),(6,0,0)], s=2)
sm('bump_s10', [(0,0,0),(1,0,0),(2,0,0),(3,1,0),(4,0,0),(5,0,0),(6,0,0)], s=10)
sm('bumpL_s1', [(0,0,0),(1,0,0),(2,0,0),(3,1,0),(4,0,0),(5,0,0),(6,0,0)], d=1, s=1)
sm('bump9_s1', [(i,0,0) for i in range(4)] + [(4,1,0)] + [(i,0,0) for i in range(5, 9)], s=1)
sm('bump9_s3', [(i,0,0) for i in range(4)] + [(4,1,0)] + [(i,0,0) for i in range(5, 9)], s=3)
sm('bump9x_s1', [(0,0,0),(1,0,0),(2.5,0,0),(3,0,0),(4,1,0),(5,0,0),(6,0,0),(7,0,0),(8,0,0)], s=1)
