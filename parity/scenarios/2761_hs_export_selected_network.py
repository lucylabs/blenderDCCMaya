"""Hypershade > File > Export Selected Network (HypershadeExportSelectedNetwork) of a selected material."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/File/Export Selected Network'], 'gui': 'recorded in GUI Maya through the real menu and dialogs (parity/ui/gui_drive_record.py, 2026-11-26); Export Selection file dialog answered with files/b16/hs_export_net.ma; the scene is unchanged (same as headless)'}

import maya.cmds as cmds
import maya.mel as mel

m = cmds.shadingNode("lambert", asShader=True, n="matA")
cmds.select(m)
mel.eval("HypershadeExportSelectedNetwork")
out_mat = sorted(cmds.ls(materials=True))
