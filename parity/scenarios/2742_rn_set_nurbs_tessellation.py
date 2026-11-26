"""Render > Set NURBS Tessellation (PerformTessellationSetup, default options) of a selected NURBS sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render/Set NURBS Tessellation']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ns")[0]
sh = cmds.listRelatives(s, shapes=True)[0]
cmds.select(s)
mel.eval("PerformTessellationSetup")
out_tess = [cmds.getAttr(sh + "." + a) for a in ("modeU", "numberU", "modeV", "numberV", "smoothEdge", "useChordHeight", "useChordHeightRatio", "chordHeightRatio", "edgeSwap", "explicitTessellationAttributes", "curvatureTolerance", "uDivisionsFactor", "vDivisionsFactor")]
