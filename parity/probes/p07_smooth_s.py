from mhelp import *
N = 13
for s in (0.1, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 3.5, 4, 10):
    pts = [(i, 0, 0) for i in range(N)]; pts[6] = (6, 1, 0)
    new(); c = cmds.curve(d=3, p=pts, n='z'); cmds.smoothCurve(c + '.cv[*]', rpo=True, s=s)
    show('ctr_s%g' % s, crv(c))
for d in (1, 2, 5):
    pts = [(i, 0, 0) for i in range(N)]; pts[6] = (6, 1, 0)
    new(); c = cmds.curve(d=d, p=pts, n='z')
    try:
        cmds.smoothCurve(c + '.cv[*]', rpo=True, s=1); show('deg%d' % d, crv(c))
    except Exception as e: print('deg%d' % d, 'FAILED', e)
# non-uniform knots
pts = [(i, 0, 0) for i in range(9)]; pts[4] = (4, 1, 0)
new(); c = cmds.curve(d=3, p=pts, k=[0,0,0,1,3,4,5,8,9,9,9], n='z'); cmds.smoothCurve(c + '.cv[*]', rpo=True, s=1); show('nonuni', crv(c))
new(); c = cmds.circle(nr=(0,0,1), r=2, n='z')[0]; cmds.move(0, 1, 0, c + '.cv[2]', r=True); cmds.smoothCurve(c + '.cv[*]', rpo=True, s=1); show('periodic', crv(c))
