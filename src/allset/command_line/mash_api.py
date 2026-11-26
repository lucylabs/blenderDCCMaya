# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's MASH Python API (``import MASH.api as mapi``) over the kit's MASH networks (operators/mash_nodes.py).

Autodesk documents ``Network(name=None)`` (``createNetwork(name='MASH Network', distributionStyle=0,
geometry='Default')``, ``addNode``, ``meshDistribute(mesh, mode=1)``, ``setPointCount``, ``getAllNodesInNetwork``,
``rename``, ``checkForNodeType``, ``getCurrentFrameData``, ...) and ``Node(nodeName)`` (``addFalloff``,
``getFalloffs``). distributionStyle: 1 Linear, 2 Radial, 3 Spherical, 6 Grid, 7 Initial State, 8 Paint Effects,
9 Volume. meshDistribute modes: 1 Scatter, 2 Vertex, 3 Random Vertex, 4 Face, 5 Random Face, 6 Voxel, 7 Selection
set, 8 Edge, 9 Random Edge, 10 UV Space. Dynamics (Bullet) calls are not in the kit yet."""

import bpy


def _mn():
    from ..operators import mash_nodes
    return mash_nodes


def _cmds():
    from . import cmds_shim
    return cmds_shim


def _select(names):
    _mn().select_mash(list(names))


class Node(object):
    """A MASH node (``name``, ``falloffs``)."""

    def __init__(self, nodeName):
        self.name = nodeName
        self.falloffs = _mn().falloffs_of(nodeName)
        self.map = None
        self.utilityNode = False

    def addFalloff(self):
        shape = _mn().add_falloff(self.name)
        self.falloffs = _mn().falloffs_of(self.name)
        fo = bpy.data.objects.get(shape[:-len("Shape")])
        _mn().select_mash([])
        if fo is not None:                  # Maya: the new falloff transform is selected
            _cmds()._select_only([fo])
        return shape

    def getFalloffs(self):
        return list(_mn().falloffs_of(self.name))

    def addGroundPlane(self, groundTranform):
        raise NotImplementedError("MASH World node ground planes are not in the kit yet")

    def addExplodeMesh(self, explodeMesh):
        raise NotImplementedError("MASH Explode is not in the kit yet")

    def snapPlacerPointsToPaintMeshes(self):
        raise NotImplementedError("MASH Placer is not in the kit yet")


class Network(object):
    """A MASH network: ``waiter``, ``distribute``, ``instancer`` (the Repro or Instancer node), ``objs``."""

    def __init__(self, name=None):
        self.networkName = name
        self.objs, self.curves = [], []
        self.position, self.scale, self.rotation, self.pid, self.time = [], [], [], [], []
        self.waiter = self.instancer = self.distribute = None
        if name:
            w = _mn().waiter_object(name)
            if w is None:
                f = _mn().find(name)
                w = f[0] if f else None
            if w is not None:
                self._attach(w.name)

    def _attach(self, w):
        net = _mn().network(w)
        self.networkName = self.waiter = w
        self.distribute = net["nodes"][0]["name"]
        self.instancer = net["output"]
        self.objs = list(net["objects"])

    def createNetwork(self, name="MASH Network", distributionStyle=0, geometry="Default"):
        cmds = _cmds()
        objs, curves = [], []
        for ob in cmds._selection():
            if ob.type == 'CURVE':
                curves.append(ob.name)
            elif ob.type in ('MESH', 'EMPTY', 'CURVES', 'META', 'SURFACE', 'FONT'):
                objs.append(ob.name)
        geo = "Instancer" if geometry == "Instancer" else "Repro"
        w = _mn().create_network(objs, name=name, geometry=geo, style=int(distributionStyle or 0))
        self.curves = curves
        self._attach(w)
        _select([w])
        return self

    def addNode(self, nodeType):
        name = _mn().add_node(self.waiter, nodeType)
        if nodeType == "MASH_Curve":
            for i, c in enumerate(self.curves):
                _mn().connect(c, "%s.inCurves[%d]" % (name, i))
        _select([name])
        return Node(name)

    def meshDistribute(self, mesh, mode=1):
        _mn().mesh_distribute(self.waiter, mesh, mode)

    def setPointCount(self, count):
        _mn().set_value(self.distribute, "pointCount", int(count))

    def getAllNodesInNetwork(self, name=None, foundNames=None, dest=True):
        net = _mn().network(self.waiter)
        return [self.waiter] + [n["name"] for n in net["nodes"]] + [net["output"]]

    def getAllNodesAndReturnList(self, waiter=True):
        return self.getAllNodesInNetwork()

    def checkForNodeType(self, typeToCheckFor=None):
        return any(n["type"] == typeToCheckFor for n in _mn().network(self.waiter)["nodes"])

    def rename(self, newPrefix, skipWaiter=False):
        w = _mn().rename_network(self.waiter, newPrefix)
        self._attach(w)
        _select([w])                        # Maya: the renamed waiter is selected

    def getCurrentFrameData(self):
        pts = _mn().points(self.waiter)
        self.position = [tuple(p) for p in pts["position"]]
        self.rotation = [tuple(p) for p in pts["rotation"]]
        self.scale = [tuple(p) for p in pts["scale"]]
        self.pid = list(pts["id"])
        self.time = [bpy.context.scene.frame_current] * len(self.pid)

    def channelToList(self, channel, destination):
        destination.extend(channel)
        return destination

    # --- Dynamics (Bullet): not in the kit yet ---------------------------------------------------------------------
    def createShellDynamics(self, *args, **kwargs):
        raise NotImplementedError("MASH Shell Dynamics (Bullet) is not in the kit yet")

    def addConstraint(self, *args, **kwargs):
        raise NotImplementedError("MASH Dynamics constraints are not in the kit yet")

    def addChannelRandom(self, *args, **kwargs):
        raise NotImplementedError("MASH Channel Random is not in the kit yet")

    def addCollider(self, *args, **kwargs):
        raise NotImplementedError("MASH Bullet colliders are not in the kit yet")

    def setInitialState(self, *args, **kwargs):
        raise NotImplementedError("MASH Dynamics initial state is not in the kit yet")

    def getSolver(self):
        return None

    def getSolverIndex(self):
        return None

    def hasDynamics(self):
        return self.checkForNodeType("MASH_Dynamics")


def getWaiterFromNode(node):
    f = _mn().find(node)
    return f[0].name if f else None


def getAllNodesInNetwork(waiter):
    return Network(waiter).getAllNodesInNetwork()
