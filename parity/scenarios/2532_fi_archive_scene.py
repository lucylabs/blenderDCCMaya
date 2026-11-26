"""File > Archive Scene (ArchiveScene) of a saved scene: the zip file next to it."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Archive Scene'], 'limit': 'the kit has no Maya ASCII writer: file -save of arch.ma writes arch.blend, so the archive is arch.blend.zip holding arch.blend and workspace.mel'}

import maya.cmds as cmds
import maya.mel as mel

import os
import zipfile
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b15")
os.makedirs(D, exist_ok=True)
cmds.polyCube(n="box")
cmds.file(rename=os.path.join(D, "arch.ma"))
cmds.file(save=True, type="mayaAscii", force=True)
z = os.path.join(D, "arch.ma.zip")
if os.path.exists(z):
    os.remove(z)
mel.eval("ArchiveScene")
out_zip = os.path.exists(z)
out_names = sorted(os.path.basename(n) for n in zipfile.ZipFile(z).namelist() if not n.endswith("/")) if out_zip else []
