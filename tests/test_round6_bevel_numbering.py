"""Edit Mesh > Bevel numbering (operators/bevel_numbering_multi.py, bevel_numbering.py): Segments > 1 and a lone
bevelled edge. Expected face vertex lists and edge ids are Maya 2027's (parity goldens 121, 454, 693, 694)."""

from importlib import import_module

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _faces(m):
    return [[int(x) for x in line.split(":")[1].split()] for line in cmds.polyInfo(m, faceToVertex=True)]


def _edges(m):
    return [frozenset(int(x) for x in line.split(":")[1].split()[:2]) for line in cmds.polyInfo(m, edgeToVertex=True)]


def _pairs(*pairs):
    return [frozenset(p) for p in pairs]


def test_one_edge_three_segments():
    _new()
    c = cmds.polyCube(n="c")[0]
    cmds.polyBevel3(c + ".e[0]", fraction=0.5, offsetAsFraction=True, segments=3, ch=1)
    assert _faces(c) == [[9, 11, 1, 0], [0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 10, 6], [9, 8, 12, 11], [8, 7, 13, 12],
                         [7, 6, 10, 13], [0, 2, 4, 6, 7, 8, 9], [10, 5, 3, 1, 11, 12, 13]]
    assert _edges(c) == _pairs((0, 1), (2, 3), (4, 5), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 10), (9, 0),
                               (11, 1), (9, 11), (10, 6), (9, 8), (8, 12), (12, 11), (8, 7), (7, 13), (13, 12),
                               (7, 6), (10, 13))


def test_patch_corner_two_segments():
    _new()
    m = cmds.polyCube(n="box")[0]
    cmds.polyBevel3(m + ".e[0]", m + ".e[4]", m + ".e[10]", fraction=0.3, segments=2, mitering=2)
    assert _faces(m) == [[5, 4, 16, 18], [4, 9, 17, 16], [7, 6, 12, 11], [6, 5, 10, 12], [9, 8, 14, 13],
                         [8, 7, 15, 14], [7, 11, 0, 15], [5, 18, 3, 10], [17, 9, 13, 1], [4, 5, 6, 7, 8, 9],
                         [10, 3, 2, 0, 11, 12], [0, 2, 1, 13, 14, 15], [16, 17, 1, 2, 3, 18]]
    assert _edges(m)[:9] == _pairs((1, 2), (0, 2), (1, 17), (2, 3), (3, 10), (11, 0), (13, 1), (15, 0), (18, 3))


def test_chamfer_off_lone_edge():
    """A lone bevelled edge: its long edge in the old face going from its first end to the other comes right after
    the chain ends' old edges."""
    _new()
    m = cmds.polyCube(n="box")[0]
    cmds.polyBevel3(m + ".e[4]", fraction=0.4, segments=2, chamfer=False)
    assert _faces(m) == [[11, 7, 0, 1], [2, 3, 5, 4], [0, 5, 3, 1], [4, 6, 9, 2], [6, 8, 10, 9], [8, 7, 11, 10],
                         [6, 4, 5, 0, 7, 8], [1, 3, 2, 9, 10, 11]]
    assert _edges(m)[8:13] == _pairs((7, 0), (9, 2), (11, 1), (6, 9), (11, 7))


def test_one_segment_lone_edge_ids():
    _new()
    c = cmds.polyCube()[0]
    cmds.polyBevel3(c + ".e[1]", fraction=0.5, offsetAsFraction=True, segments=1, ch=1)
    assert _edges(c)[9:] == _pairs((6, 2), (7, 6), (8, 3), (8, 9), (6, 8), (9, 7))
