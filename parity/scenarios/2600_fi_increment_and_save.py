"""File > Increment and Save (IncrementAndSave) of a scene saved as inc_scene.ma."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'limit': 'the kit has no Maya ASCII writer: file -save of inc_scene.ma writes inc_scene.blend, and Blender keeps its inc_scene.blend1 backup on the second save (as in 2532)', 'menu': ['File/Increment and Save']}

import maya.cmds as cmds
import maya.mel as mel

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b16")
os.makedirs(D, exist_ok=True)
import shutil
I = os.path.join(D, "inc")
shutil.rmtree(I, ignore_errors=True)
os.makedirs(I)
cmds.polyCube(n="box")
cmds.file(rename=os.path.join(I, "inc_scene.ma"))
cmds.file(save=True, type="mayaAscii", force=True)
mel.eval("IncrementAndSave")
out_sn = os.path.basename(cmds.file(q=True, sceneName=True))
out_files = sorted(os.path.relpath(os.path.join(r, f), I) for r, _d, fs in os.walk(I) for f in fs)
