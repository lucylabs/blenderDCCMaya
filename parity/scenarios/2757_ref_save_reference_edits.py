"""Reference Editor > File > Save Reference Edits (file -saveReference) after moving the referenced cube."""
PARITY = {'limit': "Save Reference Edits rewrites the referenced scene file with the edits; a kit reference is a Blender library link + overrides, and Blender can't write into a linked library file from the file that links it (and the kit has no .ma writer: r16_edits.ma is r16_edits.blend)", 'tol': {}, 'skip': ['uvs'], 'menu': ['Reference Editor/File/Save Reference Edits']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
cmds.file(new=True, force=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, b)
cmds.file(rename=os.path.join(D, "r16_edits.ma"))
src = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(src, reference=True, namespace="prop")
rn = cmds.referenceQuery(src, referenceNode=True)
cmds.move(0, 3, 0, "prop:box")
cmds.file(src, saveReference=True, referenceNode=rn)
out_edits = len(cmds.referenceQuery(rn, editStrings=True) or [])
cmds.file(new=True, force=True)
cmds.file(src, open=True, force=True)
out_pos = [round(v, 4) for v in cmds.xform("box", q=True, ws=True, t=True)]
cmds.file(new=True, force=True)
