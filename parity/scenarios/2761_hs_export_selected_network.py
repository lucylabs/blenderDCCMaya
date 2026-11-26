"""Hypershade > File > Export Selected Network (HypershadeExportSelectedNetwork) of a selected material."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/File/Export Selected Network'], 'unverified': "the runtime command acts on UI state (hyperShadePanelMenuCommand isn't in headless mayapy; it opens a file dialog): record in GUI Maya (gui_record.py)"}

import maya.cmds as cmds
import maya.mel as mel

m = cmds.shadingNode("lambert", asShader=True, n="matA")
cmds.select(m)
mel.eval("HypershadeExportSelectedNetwork")
out_mat = sorted(cmds.ls(materials=True))
