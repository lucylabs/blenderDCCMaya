"""Dump every MtoA (Arnold for Maya) node type's attributes, plus the Arnold attributes MtoA adds to Maya's own
nodes, through public maya.cmds queries only (listAttr / attributeQuery / getAttr / nodeType / getClassification).

    . <env with MAYA_MODULE_PATH=~/apps/mtoa2027 and the no-telemetry variables>
    flock -o /tmp/claude-1000/mayapy.lock mayapy master/maya_dump_arnold.py

MtoA is not installed system-wide on this machine: the Maya 2027 bundle's MtoA package (~/Downloads/maya2027/
Packages/package.tgz, the installer's "extract" mode) is unpacked to ~/apps/mtoa2027 and found through
MAYA_MODULE_PATH. Writes master/mtoa2027_nodes.json:

{"mtoa": version, "arnold": version, "maya": version,
 "nodes": {type: {"inherited": [...], "classification": [...], "created": [new nodes besides the node],
                  "all": [listAttr order], "keyable": [...], "attrs": {long: {"sn", "at", "type", "default",
                  "value", "min", "max", "smin", "smax", "enum", "k", "r", "w", "c", "h", "multi", "children",
                  "parent", "color"}}}},
 "extensions": {maya node type: {attr: {...}}},           # ai* attributes on Maya's own nodes
 "globals": {node: {"type", "all", "keyable", "attrs"}}}  # defaultArnoldRenderOptions / Driver / Filter / ...
"""

import json
import os

import maya.standalone

maya.standalone.initialize(name="python")
import maya.cmds as cmds  # noqa: E402

cmds.loadPlugin("mtoa", quiet=True)


def q(node, attr, **kw):
    try:
        return cmds.attributeQuery(attr, node=node, **kw)
    except Exception:
        return None


def jsonable(v):
    if isinstance(v, (list, tuple)):
        return [jsonable(x) for x in v]
    if isinstance(v, (int, float, str, bool)) or v is None:
        return v
    return repr(v)


def attr_rec(node, attr):
    rec = {"sn": q(node, attr, shortName=True), "at": q(node, attr, attributeType=True),
           "k": q(node, attr, keyable=True), "r": q(node, attr, readable=True), "w": q(node, attr, writable=True),
           "c": q(node, attr, connectable=True), "h": q(node, attr, hidden=True), "multi": q(node, attr, multi=True),
           "color": q(node, attr, usedAsColor=True)}
    ch = q(node, attr, listChildren=True)
    if ch:
        rec["children"] = ch
    par = q(node, attr, listParent=True)
    if par:
        rec["parent"] = par[0]
    if q(node, attr, minExists=True):
        rec["min"] = jsonable(q(node, attr, minimum=True))
    if q(node, attr, maxExists=True):
        rec["max"] = jsonable(q(node, attr, maximum=True))
    if q(node, attr, softMinExists=True):
        rec["smin"] = jsonable(q(node, attr, softMin=True))
    if q(node, attr, softMaxExists=True):
        rec["smax"] = jsonable(q(node, attr, softMax=True))
    if rec["at"] == "enum":
        rec["enum"] = q(node, attr, listEnum=True)
    d = q(node, attr, listDefault=True)
    if d is not None:
        rec["default"] = jsonable(d)
    try:
        rec["type"] = cmds.getAttr(node + "." + attr, type=True)
    except Exception as ex:
        rec["type_error"] = str(ex).strip()[:80]
    try:
        rec["value"] = jsonable(cmds.getAttr(node + "." + attr))
    except Exception as ex:
        rec["value_error"] = str(ex).strip()[:120]
    if rec["multi"]:
        try:
            rec["mi"] = cmds.getAttr(node + "." + attr, multiIndices=True)
        except Exception:
            pass
    return rec


def node_rec(node, attrs=None):
    all_attrs = cmds.listAttr(node) or []
    keyable = cmds.listAttr(node, keyable=True) or []
    out = {"all": all_attrs, "keyable": keyable, "attrs": {}}
    for a in (attrs if attrs is not None else all_attrs):
        if "." in a:            # a multi compound's children appear as "parent.child" in listAttr
            child = a.rsplit(".", 1)[1]
            if child not in out["attrs"]:
                out["attrs"][child] = attr_rec(node, child)
            continue
        out["attrs"][a] = attr_rec(node, a)
    return out


def main():
    data = {"mtoa": cmds.pluginInfo("mtoa", q=True, version=True), "maya": cmds.about(installedVersion=True),
            "nodes": {}, "extensions": {}, "globals": {}}
    try:
        data["arnold"] = cmds.arnoldPlugins(q=True, version=True) if hasattr(cmds, "arnoldPlugins") else None
    except Exception:
        data["arnold"] = None
    types = sorted(cmds.pluginInfo("mtoa", q=True, dependNode=True) or [])
    for t in types:
        cmds.file(new=True, force=True)
        before = set(cmds.ls())
        try:
            node = cmds.createNode(t)
        except Exception as ex:
            data["nodes"][t] = {"error": str(ex)}
            continue
        created = sorted(set(cmds.ls()) - before - {node})
        rec = node_rec(node)
        rec["name"] = node
        rec["inherited"] = cmds.nodeType(node, inherited=True)
        rec["classification"] = cmds.getClassification(t)
        rec["created"] = created
        rec["aliases"] = cmds.aliasAttr(node, q=True) or []      # [alias, attribute, ...] (listAttr shows the alias)
        parent = cmds.listRelatives(node, parent=True)
        if parent:
            rec["parent"] = parent[0]
        data["nodes"][t] = rec
        print(t, len(rec["all"]))
    # Arnold attributes on Maya's own nodes
    cmds.file(new=True, force=True)
    maya_nodes = {
        "mesh": cmds.listRelatives(cmds.polyCube()[0], shapes=True)[0],
        "nurbsCurve": cmds.listRelatives(cmds.circle()[0], shapes=True)[0],
        "nurbsSurface": cmds.listRelatives(cmds.sphere()[0], shapes=True)[0],
        "camera": "perspShape",
        "transform": cmds.createNode("transform"),
        "locator": cmds.listRelatives(cmds.spaceLocator()[0], shapes=True)[0],
        "pointLight": cmds.pointLight(), "spotLight": cmds.spotLight(), "directionalLight": cmds.directionalLight(),
        "areaLight": cmds.shadingNode("areaLight", asLight=True), "ambientLight": cmds.ambientLight(),
        "volumeLight": cmds.shadingNode("volumeLight", asLight=True),
        "lambert": cmds.shadingNode("lambert", asShader=True), "blinn": cmds.shadingNode("blinn", asShader=True),
        "standardSurface": cmds.shadingNode("standardSurface", asShader=True),
        "openPBRSurface": cmds.shadingNode("openPBRSurface", asShader=True),
        "file": cmds.shadingNode("file", asTexture=True), "shadingEngine": "initialShadingGroup",
        "renderLayer": "defaultRenderLayer", "displacementShader": cmds.shadingNode("displacementShader", asShader=True),
        "particle": cmds.particle()[1], "nParticle": cmds.nParticle()[1],
    }
    for t, node in maya_nodes.items():
        if cmds.nodeType(node) == "transform" and t != "transform":
            node = cmds.listRelatives(node, shapes=True)[0]
        ai = [a for a in (cmds.listAttr(node) or []) if a.startswith("ai") or a.startswith("arnold")]
        rec = {"node": node, "attrs": {}, "aliases": cmds.aliasAttr(node, q=True) or [], "keyable_ai": [a for a in (cmds.listAttr(node, keyable=True) or [])
                                                            if a.startswith("ai")], "all_ai": ai}
        for a in ai:
            if "." not in a:
                rec["attrs"][a] = attr_rec(node, a)
        data["extensions"][t] = rec
    # render globals
    cmds.file(new=True, force=True)
    before = set(cmds.ls())
    import mtoa.core
    mtoa.core.createOptions()
    created = sorted(set(cmds.ls()) - before)
    data["globals_created"] = created
    for node in created:
        rec = node_rec(node)
        rec["type"] = cmds.nodeType(node)
        rec["connections"] = cmds.listConnections(node, connections=True, plugs=True) or []
        data["globals"][node] = rec
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mtoa2027_nodes.json")
    with open(path, "w") as fh:
        json.dump(data, fh, indent=0, sort_keys=True)
    print(len(data["nodes"]), "node types ->", path)


main()
maya.standalone.uninitialize()
