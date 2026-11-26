"""Mesh Display > Lock Normals (polyNormalPerVertex -freezeNormal) then a vertex moved: normals stay."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['normals'], 'menu': ['Mesh Display/Lock Normals'],
          'accepted': "Follows GUI Maya, not mayapy: the kit locks the soft sphere an artist sees in GUI Maya (smooth "
                      "normals, like 65's decision 2026-11-24) and keeps those normals when a vertex moves. Run from a "
                      "script (headless mayapy, and GUI Maya driven by the same script: golden_gui identical) Maya "
                      "locks a fresh polySphere's normals as flat face normals, because every edge of a primitive that "
                      "was never drawn reads hard (64's hardened result exactly). So the locked normals are not "
                      "compared; points, the moved vertex and out_locked are",
          'accepted_skip': {'normals': ['ballShape']}}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polyNormalPerVertex(s, freezeNormal=True)
cmds.move(0, 0.5, 0, s + ".vtx[10]", relative=True)
out_locked = cmds.polyNormalPerVertex(s + ".vtx[10]", q=True, freezeNormal=True)
