"""namespace -add chr, a cube named chr:body, namespace -set chr and a default cube, back to the root."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cmds.namespace(add="chr")
body = cmds.polyCube(n="chr:body")[0]
cmds.namespace(set="chr")
c = cmds.polyCube()[0]
cmds.namespace(set=":")
d = cmds.polyCube()[0]
out_names = [body, c, d]
out_namespaces = [n for n in cmds.namespaceInfo(":", listOnlyNamespaces=True) if n not in ("UI", "shared")]
out_in_chr = cmds.namespaceInfo("chr", listNamespace=True)
