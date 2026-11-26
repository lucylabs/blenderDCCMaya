"""Skin layers: add an empty layer L2 on top (ngst2Layers -addLayer): layer list, current layer, its weights empty, skin unchanged."""
PARITY = {"issues": [106, 164], "tol": {"out": 1e-4}, "skip": ["uvs"], "dump": ["skin"]}

import json

import maya.cmds as cmds
import maya.mel as mel

m = cmds.polyCylinder(h=4, sx=4, sy=2, n="tube")[0]
cmds.select(clear=True)
j1 = cmds.joint(p=(0, -2, 0), n="j1")
j2 = cmds.joint(p=(0, 0, 0), n="j2")
j3 = cmds.joint(p=(0, 2, 0), n="j3")
sc = cmds.skinCluster([j1, j2, j3], m, toSelectedBones=True, n="skin")[0]
nv = cmds.polyEvaluate(m, v=True)
out_before = [cmds.skinPercent(sc, "%s.vtx[%d]" % (m, i), q=True, v=True) for i in range(nv)]
cmds.select(m)
mel.eval("InitializeSkinLayers")


def layers():
    return [(d["name"], d["enabled"], round(d["opacity"], 4), d["index"])
            for d in json.loads(cmds.ngst2Layers(sc, q=True, listLayers=True))]


def layer_weights(layer_id):
    return [cmds.ngst2Layers(sc, q=True, vertexInfluenceWeights=True, layerId=layer_id, vertexId=i) for i in range(nv)]

out_new = cmds.ngst2Layers(sc, addLayer=True, name="L2")
out_layers = layers()
out_current = cmds.ngst2Layers(sc, q=True, currentLayer=True)
out_after = [cmds.skinPercent(sc, "%s.vtx[%d]" % (m, i), q=True, v=True) for i in range(nv)]
