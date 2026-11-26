from mhelp import *
def off(tag, make, **kw):
    new(); c = make()
    try:
        r = cmds.offsetCurve(c, ch=False, **kw)
        for i, o in enumerate(r):
            show(tag + ('' if i == 0 else '_%d' % i), crv(o))
    except Exception as e: print(tag, 'FAILED', e)
P = [(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)]
off('line_d1', lambda: cmds.curve(d=3, p=[(0,0,0),(1,0,0),(2,0,0),(3,0,0)], n='c'), d=1, nr=(0,0,1))
off('line1span_d1', lambda: cmds.curve(d=1, p=[(0,0,0),(3,0,0)], n='c'), d=1, nr=(0,0,1))
off('lineuneven_d1', lambda: cmds.curve(d=3, p=[(0,0,0),(.5,0,0),(2.5,0,0),(3,0,0)], n='c'), d=1, nr=(0,0,1))
off('poly_d05', lambda: cmds.curve(d=1, p=[(0,0,0),(2,0,0),(2,2,0)], n='c'), d=0.5, nr=(0,0,1))
off('poly_dm05', lambda: cmds.curve(d=1, p=[(0,0,0),(2,0,0),(2,2,0)], n='c'), d=-0.5, nr=(0,0,1))
off('poly_d05_cb1', lambda: cmds.curve(d=1, p=[(0,0,0),(2,0,0),(2,2,0)], n='c'), d=0.5, nr=(0,0,1), cb=1)
off('poly_d05_cb2', lambda: cmds.curve(d=1, p=[(0,0,0),(2,0,0),(2,2,0)], n='c'), d=0.5, nr=(0,0,1), cb=2)
off('poly_d05_cr', lambda: cmds.curve(d=1, p=[(0,0,0),(2,0,0),(2,2,0)], n='c'), d=-0.5, nr=(0,0,1), cr=1)
off('arc_d1', lambda: cmds.circle(nr=(0,0,1), r=3, n='c', sw=90, s=2)[0], d=1, nr=(0,0,1))
off('circ_d1', lambda: cmds.circle(nr=(0,1,0), r=3, n='c')[0], d=1)
off('circ_d1_tol', lambda: cmds.circle(nr=(0,1,0), r=3, n='c')[0], d=1, tol=0.001)
off('circ_d1_sd', lambda: cmds.circle(nr=(0,1,0), r=3, n='c')[0], d=1, sd=2)
off('circ_dm1', lambda: cmds.circle(nr=(0,1,0), r=3, n='c')[0], d=-1)
off('C_d05', lambda: cmds.curve(d=3, p=P, n='c'), d=0.5, nr=(0,0,1))
off('C_d05_tol1', lambda: cmds.curve(d=3, p=P, n='c'), d=0.5, nr=(0,0,1), tol=0.1)
off('C_d05_tol3', lambda: cmds.curve(d=3, p=P, n='c'), d=0.5, nr=(0,0,1), tol=0.001)
off('C_d05_sd1', lambda: cmds.curve(d=3, p=P, n='c'), d=0.5, nr=(0,0,1), sd=1)
off('C_d05_sd10', lambda: cmds.curve(d=3, p=P, n='c'), d=0.5, nr=(0,0,1), sd=10)
off('bez_d02', lambda: cmds.curve(d=3, p=[(0,0,0),(1,1,0),(2,1,0),(3,0,0)], n='c'), d=0.2, nr=(0,0,1))
off('bez_d02_tol', lambda: cmds.curve(d=3, p=[(0,0,0),(1,1,0),(2,1,0),(3,0,0)], n='c'), d=0.2, nr=(0,0,1), tol=1)
