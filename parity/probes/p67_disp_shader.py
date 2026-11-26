"""displacementShader: its own attributes (name, type, default, readable/writable), inherited types, the list it
joins and what connecting it to a shading group's displacementShader shows."""
from mhelp import *
new()
ds = cmds.shadingNode("displacementShader", asShader=True)
show('name', ds)
show('inherited', cmds.nodeType(ds, inherited=True))
base = set(cmds.listAttr(cmds.createNode('shadingDependNode')) or []) if False else set()
rows = []
for a in cmds.listAttr(ds) or []:
    if '.' in a:
        continue
    try:
        if cmds.attributeQuery(a, node=ds, listParent=True):
            continue
    except Exception:
        pass
    try:
        v = cmds.getAttr(ds + '.' + a)
    except Exception as e:
        v = 'ERR'
    rows.append((a, cmds.getAttr(ds + '.' + a, type=True) if v != 'ERR' else None, v,
                 cmds.attributeQuery(a, node=ds, shortName=True),
                 cmds.attributeQuery(a, node=ds, readable=True), cmds.attributeQuery(a, node=ds, writable=True),
                 cmds.attributeQuery(a, node=ds, listChildren=True)))
show('attrs', rows[-20:])
show('conns', cmds.listConnections(ds, c=True, p=True))
sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, n="dSG")
cmds.connectAttr(ds + ".displacement", sg + ".displacementShader")
show('sgconn', cmds.listConnections(sg + '.displacementShader', s=True, p=True))
show('sel', cmds.ls(sl=True))
