"""Fields/Solvers > Create Rigid Body Solver (CreateRigidBodySolver: rigidSolver -create)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Create Rigid Body Solver']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("CreateRigidBodySolver")
out_s = sorted(cmds.ls(type="rigidSolver"))
