"""UV Editor > Modify > Layout Along (LayoutUVAlong, default options) on a cube's shells."""
PARITY = {'tol': {'uv': 3e-4}, 'skip': [], 'menu': ['UV Editor/Modify/Layout Along'], 'accepted': 'Kit nudges a later shell\'s UVs that land on another shell\'s UV of the same vertex 2e-4 towards its face (edge-to-edge shells; Blender joins equal UVs of a vertex), like the Cut nudge (decision 2026-11-24)'}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.polyCube(n="box")[0]
cmds.polyAutoProjection(c + ".f[*]")
cmds.select(c + ".f[*]")
mel.eval("LayoutUVAlong")
out_n = cmds.polyEvaluate(c, uvcoord=True)
out_shells = cmds.polyEvaluate(c, uvShell=True)
