"""Maya parity round 6 (extrusion): polyExtrudeFacet's side edges run from the old vertex to the new one (polySmooth
numbers by edge direction, golden 151); Local Scale scales about the face's edge-length weighted centre (golden 458);
an extrusion along a curve turns onto a chord's reverse when that is the smaller turn (golden 426)."""

from importlib import import_module

import bmesh
from mathutils import Vector

import kit

ef = import_module(kit.MODULE + ".operators.extrude_face")
ec = import_module(kit.MODULE + ".operators.extrude_curve")


def _cube():
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.normal_update()
    bm.faces.ensure_lookup_table()
    return bm


def test_side_edges_run_old_to_new():
    bm = _cube()
    old = len(bm.verts)
    top = max(bm.faces, key=lambda f: f.calc_center_median().z)
    ef.extrude(bm, [top], local_translate_z=1.0)
    bm.verts.index_update()
    sides = [e for e in bm.edges if (e.verts[0].index < old) != (e.verts[1].index < old)]
    assert len(sides) == 4, len(sides)
    assert all(e.verts[0].index < old for e in sides), [(e.verts[0].index, e.verts[1].index) for e in sides]
    assert len(bm.faces) == 10 and all(f.is_valid for f in bm.faces)
    bm.free()


def test_perimeter_centre_of_a_trapezoid():
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in ((-2, 0, 0), (2, 0, 0), (1, 1, 0), (-1, 1, 0))]
    f = bm.faces.new(vs)
    c = ef.perimeter_centre(f)
    # edges 4 (y 0), 2 (y 1) and two slants of sqrt(2) (y 0.5): below the vertex mean (y 0.5)
    s = 2 ** 0.5
    want = (0 * 4 + 1 * 2 + 0.5 * 2 * s) / (4 + 2 + 2 * s)
    assert abs(c.x) < 1e-6 and abs(c.y - want) < 1e-6, c
    bm.free()


def test_local_scale_about_perimeter_centre():
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in ((-2, 0, 0), (2, 0, 0), (1, 1, 0), (-1, 1, 0))]
    bm.faces.new(vs)
    bm.normal_update()
    bm.faces.ensure_lookup_table()
    centre = ef.perimeter_centre(bm.faces[0])
    old = [v.co.copy() for v in bm.verts]
    caps, _moved = ef.extrude(bm, [bm.faces[0]], local_scale_x=0.5, local_scale_y=0.5, local_scale_z=0.5)
    got = sorted(tuple(round(c, 6) for c in v.co) for v in caps[0].verts)
    want = sorted(tuple(round(c, 6) for c in centre + (p - centre) * 0.5) for p in old)
    assert got == want, (got, want)
    bm.free()


def test_curve_turns_onto_the_smaller_side():
    # the chord leaves the face 95 degrees from its normal: Maya aims the face at the reversed chord (an 85 degree
    # turn about Y, +X goes up to +Z), not at the chord (a 95 degree turn the other way, +X goes down)
    centre, normal = Vector((0, 0, 0)), Vector((0, 0, 1))
    point = Vector((1.0, 0.0, -0.0875))
    out = ec.place([(centre, normal, [(1, "v", Vector((1, 0, 0)))])], [point], 1)
    off = out["v"] - point
    assert off.z > 0.99, off
    # a chord ahead of the face turns the usual way
    point = Vector((0.0, 0.0, 2.0))
    out = ec.place([(centre, normal, [(1, "v", Vector((1, 0, 0)))])], [point], 1)
    assert (out["v"] - point - Vector((1, 0, 0))).length < 1e-9
