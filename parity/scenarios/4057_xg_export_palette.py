"""Generate > Export Collections (xgenm.exportPalette): the .xgen file's sections and attributes (header, dates and paths left out)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Export Collections or Descriptions...'], 'dump': ['xgen']}

import maya.cmds as cmds

import os
import xgenm as xg
xg.setProjectPath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files", "b40", "xgproj") + "/")
plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2, n="skin")[0]
cmds.select(plane)
xg.createDescription("collection1", "description1", "Spline", "Random", "Renderman", "Guides")
import tempfile
path = os.path.join(tempfile.mkdtemp(), "xg_export_palette.xgen")
xg.exportPalette("collection1", path)
out_sections = []
for line in open(path).read().splitlines():
    if line and not line.startswith(("#", "\t", " ")):
        out_sections.append(line.split()[0])
out_keys = sorted(set(line.split()[0] for line in open(path).read().splitlines() if line.startswith("\t") and line.split() and "Path" not in line))
