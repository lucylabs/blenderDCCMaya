"""File interop in mayapy (scenarios 300+): export the scenario's scene to FBX / OBJ / Alembic / USD (Maya's own
translators, default artist options) and import a file the kit wrote back into a fresh scene.

Public maya.cmds / maya.mel only. USD needs the mayaUsd plug-in (not installed with this Maya: skipped).
"""

import os

import maya.cmds as cmds
import maya.mel as mel

import common

PLUGINS = {"fbx": "fbxmaya", "obj": "objExport", "abc": "AbcExport", "usd": "mayaUsdPlugin", "ma": None}
IMPORT_PLUGINS = {"fbx": "fbxmaya", "obj": "objExport", "abc": "AbcImport", "usd": "mayaUsdPlugin", "ma": None}


def _load(plug):
    if plug is None:          # Maya ASCII: built in
        return True
    try:
        cmds.loadPlugin(plug, quiet=True)
        return True
    except Exception as ex:
        print("plug-in %s not loaded: %s" % (plug, ex))
        return False


def _roots():
    out = []
    for t in cmds.ls(assemblies=True, long=True) or []:
        if t.strip("|") in common.STARTUP_CAMERAS:
            continue
        out.append(t)
    return out


def _frame_range():
    curves = cmds.ls(type="animCurve") or []
    times = []
    for c in curves:
        times += cmds.keyframe(c, q=True, timeChange=True) or []
    if not times:
        return 1, 1
    return int(min(times)), int(max(times))


def export(fmt, path):
    """Write the current scene (Export All) to ``path``; returns None or an error text."""
    if not _load(PLUGINS[fmt]):
        return "plug-in %s not available" % PLUGINS[fmt]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if fmt == "fbx":
        # File > Export All, FBX with the exporter's defaults (FBXResetExport) plus smoothing groups
        mel.eval("FBXResetExport")
        # no FBX log file: Maya writes it under ~/maya/FBX/Logs, which the harness must not touch
        mel.eval("catchQuiet(`FBXExportGenerateLog -v false`)")
        mel.eval("FBXExportSmoothingGroups -v true")
        mel.eval("FBXExportSkins -v true")
        mel.eval("FBXExportShapes -v true")
        mel.eval("FBXExportUpAxis y")
        cmds.file(path, force=True, exportAll=True, type="FBX export", options="v=0;")
    elif fmt == "obj":
        cmds.file(path, force=True, exportAll=True, type="OBJexport",
                  options="groups=1;ptgroups=1;materials=1;smoothing=1;normals=1")
    elif fmt == "abc":
        lo, hi = _frame_range()
        roots = " ".join("-root %s" % r for r in _roots())
        cmds.AbcExport(j="-frameRange %d %d -uvWrite -writeFaceSets -dataFormat ogawa %s -file %s"
                       % (lo, hi, roots, path))
    elif fmt == "usd":
        cmds.file(path, force=True, exportAll=True, type="USD Export")
    elif fmt == "ma":
        # File > Save Scene As, Maya ASCII (the whole scene as Maya saves it); the scene keeps its name
        cmds.file(path, force=True, exportAll=True, type="mayaAscii", preserveReferences=True)
    return None


def import_file(fmt, path):
    """File > Import of a kit-written file into the current (fresh) scene."""
    if not _load(IMPORT_PLUGINS[fmt]):
        raise RuntimeError("plug-in %s not available" % IMPORT_PLUGINS[fmt])
    if fmt == "fbx":
        # FBXImport (the translator's own command): ``file -i -type FBX`` in mayapy brought no animation curves
        mel.eval("FBXResetImport")
        mel.eval("catchQuiet(`FBXImportGenerateLog -v false`)")
        mel.eval('FBXImport -f "%s"' % path.replace("\\", "/"))
    elif fmt == "obj":
        cmds.file(path, i=True, type="OBJ", ignoreVersion=True, options="mo=1")
    elif fmt == "abc":
        cmds.AbcImport(path, mode="import")
    elif fmt == "usd":
        cmds.file(path, i=True, type="USD Import")
    elif fmt == "ma":
        # File > Open Scene of the kit's .ma
        cmds.file(path, open=True, force=True, type="mayaAscii", ignoreVersion=True)
