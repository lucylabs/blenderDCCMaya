"""nParticles > Per-Point Emission Rates (PerPointEmissionRates) of a selected point emitter."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nParticles/Per-Point Emission Rates']}

import maya.cmds as cmds
import maya.mel as mel

pt = cmds.particle(p=[(0, 0, 0), (1, 0, 0)], n="src")[0]
cmds.select(pt)
e = cmds.emitter(pt, type="omni", n="em")[-1]
cmds.select(e)
mel.eval("PerPointEmissionRates")
out_a = [a for a in cmds.listAttr(cmds.listRelatives(pt, shapes=True)[0]) if "Rate" in a and "PP" in a]
