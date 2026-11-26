from mhelp import *
def go(tag, make, **kw):
    new(); c = make(); show(tag + '_in', crv(c))
    try:
        cmds.rebuildCurve(c, rpo=True, rt=0, **dict(dict(kr=0), **kw)); show(tag, crv(c))
    except Exception as e:
        print(tag, 'FAILED', e)
go('circ_s8', lambda: cmds.circle(nr=(0,0,1), r=2, n='c')[0], s=8, d=3)
go('circ_s4', lambda: cmds.circle(nr=(0,0,1), r=2, n='c')[0], s=4, d=3)
go('circ_s5_d1', lambda: cmds.circle(nr=(0,0,1), r=2, n='c')[0], s=5, d=1)
go('circ_s1', lambda: cmds.circle(nr=(0,0,1), r=2, n='c')[0], s=1, d=3)
go('circ_kr1', lambda: cmds.circle(nr=(0,0,1), r=2, n='c')[0], s=6, d=3, kr=1)
go('sq_s4', lambda: cmds.curve(d=1, p=[(0,0,0),(2,0,0),(2,2,0),(0,2,0),(0,0,0)], n='c'), s=4, d=3)
go('helix', lambda: cmds.curve(d=3, p=[(1,0,0),(0,1,.5),(-1,0,1),(0,-1,1.5),(1,0,2),(0,1,2.5)], n='c'), s=5, d=3)
go('rat', lambda: cmds.curve(d=2, pw=[(0,0,0,1),(1,1,0,.5),(2,0,0,1)], k=[0,0,1,1], n='c'), s=2, d=3)
go('Z_s1', lambda: cmds.curve(d=1, p=[(0,0,0),(1,0,0),(2,1,0),(3,1,0)], n='c'), s=1, d=1)
go('C_d1s1', lambda: cmds.curve(d=3, p=[(0,0,0),(2,3,0),(4,-1,0),(6,2,0),(8,0,0)], n='c'), s=1, d=1)
go('C_d2s1kr1', lambda: cmds.curve(d=3, p=[(0,0,0),(2,3,0),(4,-1,0),(6,2,0),(8,0,0)], n='c'), s=1, d=2, kr=1)
go('C_d1s2kr1', lambda: cmds.curve(d=3, p=[(0,0,0),(2,3,0),(4,-1,0),(6,2,0),(8,0,0)], n='c'), s=2, d=1, kr=1)
go('C_d5s3', lambda: cmds.curve(d=3, p=[(0,0,0),(2,3,0),(4,-1,0),(6,2,0),(8,0,0)], n='c'), s=3, d=5)
go('C_d7s1', lambda: cmds.curve(d=3, p=[(0,0,0),(2,3,0),(4,-1,0),(6,2,0),(8,0,0)], n='c'), s=1, d=7)
go('tiny', lambda: cmds.curve(d=3, p=[(0,0,0),(.02,.03,0),(.04,-.01,0),(.06,.02,0),(.08,0,0)], n='c'), s=4, d=3)
