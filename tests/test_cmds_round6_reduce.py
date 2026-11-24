"""maya.cmds look-alike, Mesh > Reduce (operators/poly_reduce.py): Percentage = the share of vertices removed, like
Maya 2027 polyReduce version 1 (a 20 x 20 sphere: 191 vertices left at 50, 267 at 30; parity rows 57, 745), and a
polyTweak under polyReduce1 when points were moved first (row 746)."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _vertices(name):
    ob = bpy.data.objects[name]
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    n = len(ev.to_mesh().vertices)
    ev.to_mesh_clear()
    return n


def test_reduce_percentage_counts_vertices():
    _new()
    ball = cmds.polySphere()[0]
    cmds.polyReduce(ball, ver=1, percentage=50)
    assert _vertices(ball) == 191
    ball2 = cmds.polySphere(sx=20, sy=20)[0]
    cmds.polyReduce(ball2, ver=1, p=30)
    assert _vertices(ball2) == 267
    assert cmds.polyEvaluate(ball2, vertex=True) == 267


def test_reduce_after_moved_points_lists_poly_tweak():
    _new()
    pl = cmds.polyPlane(w=4, h=4, sx=12, sy=12, n="pl")[0]
    cmds.move(0, 1, 0, pl + ".vtx[84]", r=True)
    cmds.polyReduce(pl, ver=1, p=30)
    names = [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[pl])]
    assert names == ["polyReduce1", "polyTweak1", "polyPlane1"], names
