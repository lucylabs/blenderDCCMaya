"""rotationInterpolation -c quaternionSquad: rotate samples (euler xyz, degrees) for 2, 3, 4 keys, even and uneven times."""
from mhelp import *
def run(keys, step=0.5):
    new(); c = cmds.polyCube(n='box')[0]
    for t, v in keys:
        for a, x in zip('XYZ', v):
            cmds.setKeyframe(c, attribute='rotate' + a, t=t, v=x)
    cmds.rotationInterpolation(c + '.rotateX', c + '.rotateY', c + '.rotateZ', convert='quaternionSquad')
    t0, t1 = keys[0][0], keys[-1][0]
    out = []
    t = t0
    while t <= t1 + 1e-9:
        out.append([t] + list(cmds.getAttr(c + '.rotate', time=t)[0]))
        t += step
    tans = {a: (cmds.keyTangent(c, attribute='rotate' + a, q=True, itt=True), cmds.keyTangent(c, attribute='rotate' + a, q=True, ott=True)) for a in 'XYZ'}
    return dict(keys=keys, samples=out, tans=tans)
if __name__ == "__main__":
    show('k3', run([(1, (0, 0, 0)), (12, (90, 45, 0)), (24, (30, 120, 0))]))
    show('k2', run([(1, (0, 0, 0)), (12, (90, 45, 0))]))
    show('k4', run([(1, (0, 0, 0)), (12, (90, 45, 0)), (24, (30, 120, 0)), (30, (10, 20, 60))]))
    show('k3even', run([(0, (0, 0, 0)), (10, (90, 45, 0)), (20, (30, 120, 0))]))
    show('k3z', run([(0, (0, 0, 0)), (10, (0, 0, 90)), (20, (0, 0, 180))]))
