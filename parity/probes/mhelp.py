"""Probe helpers for mayapy (public maya.cmds / OpenMaya API only)."""
import sys, json
import maya.standalone
maya.standalone.initialize(name='python')
import maya.cmds as cmds
import maya.api.OpenMaya as om

def fn(name):
    sl = om.MSelectionList(); sl.add(name)
    dp = sl.getDagPath(0)
    try:
        return om.MFnNurbsCurve(dp)
    except Exception:
        return om.MFnNurbsSurface(dp)

def crv(name):
    f = om.MFnNurbsCurve(om.MSelectionList().add(name).getDagPath(0))
    return dict(deg=f.degree, spans=f.numSpans, form=f.form,
                cvs=[tuple(round(c, 9) for c in (p.x, p.y, p.z)) for p in f.cvPositions()],
                w=[round(p.w, 9) for p in f.cvPositions()],
                knots=[round(k, 9) for k in f.knots()])

def srf(name):
    f = om.MFnNurbsSurface(om.MSelectionList().add(name).getDagPath(0))
    return dict(du=f.degreeInU, dv=f.degreeInV, nu=f.numCVsInU, nv=f.numCVsInV, fu=f.formInU, fv=f.formInV,
                ku=[round(k, 9) for k in f.knotsInU()], kv=[round(k, 9) for k in f.knotsInV()],
                cvs=[tuple(round(c, 9) for c in (p.x, p.y, p.z)) for p in f.cvPositions()])

def new():
    cmds.file(new=True, force=True)

def show(tag, d):
    print(tag, json.dumps(d))
