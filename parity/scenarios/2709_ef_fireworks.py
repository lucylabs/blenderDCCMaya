"""Effects > Fireworks (Fireworks, default options)."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Effects/Fireworks'],
          'limit': "the rig (64 nodes: names, hierarchy, types, visibility, constraints, cone scales, selection) matches; "
                   "FireworksBurstPositionManip sits at the centre of Maya's random burst positions (Maya's own random "
                   "draws, not reproducible; the kit leaves it at the origin) and FireworksRocketsGroup's pivot "
                   "(0, 0.7, 0) comes from Maya's own grouping of its particle / field nodes (no documented rule)"}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Fireworks")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True, shapes=True)) - {"camera"})
