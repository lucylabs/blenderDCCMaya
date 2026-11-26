"""Mesh Display > Lock Normals (polyNormalPerVertex -freezeNormal) then a vertex moved: normals stay."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['normals'], 'menu': ['Mesh Display/Lock Normals'],
          'accepted': "Locked normals not compared, as in 65: Maya run from a script (mayapy and GUI Maya, golden_gui "
                      "identical) locks a fresh polySphere's normals as flat face normals (every edge of a fresh "
                      "primitive reads hard before it is drawn, 64's hardened result exactly); the kit builds the soft "
                      "sphere GUI Maya shows and locks those. Points, the moved vertex and out_locked are compared",
          'accepted_skip': {'normals': ['ballShape']}}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyNormalPerVertex(s, freezeNormal=True)
cmds.move(0, 0.5, 0, s + ".vtx[10]", relative=True)
out_locked = cmds.polyNormalPerVertex(s + ".vtx[10]", q=True, freezeNormal=True)
