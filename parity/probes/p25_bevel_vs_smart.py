"""polyBevel3 (offset 0.19 absolute) vs PolySmartBevel on cube e0 / e4 / e[0,1]: same numbering?"""
from mhelp import *
from p23_smartbevel import mesh
for es in ([0], [4], [0, 1]):
    new(); c = cmds.polyCube(n='box')[0]
    cmds.polyBevel3([c + '.e[%d]' % e for e in es], offset=0.19 if len(es) == 1 else 0.094629, offsetAsFraction=False, segments=1, chamfer=True)
    show('bevel3_%s' % es, dict(zip(('pts', 'faces'), mesh(c))))
