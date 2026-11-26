# SPDX-License-Identifier: GPL-3.0-or-later
"""Trax Match Clips: a clip's offset (Maya's ``animClip.offsetXform``) and how the clip result uses it.

Maya 2027.3, measured in mayapy through ``clipMatching`` and ``getAttr -time`` (parity 2931-2935; probes kept in the
report of the tag ``gaps``): matching needs an offset object (Set Clip Ghost Root). With P = the offset object's pose
as a row-vector matrix R x T (Maya's convention; R from its rotate channels and rotate order), source pose P_s (the
clip to offset, at its percentage) and destination pose P_d:

- rotation offset Rm: None = identity; Full = R_s^-1 R_d; Projected = a rotation about Y by
  twist_Y(R_d) - twist_Y(R_s) (the twist of each pose's quaternion about the Y axis, swing-twist split);
- translation offset t: None = 0; Full = T_d - T_s Rm; Projected = the same with Y = 0;
- offsetXform = [Rm, 0; t, 1] (16 numbers, row major, as ``getAttr <clip>.offsetXform``).

The clip then plays its offset object's translate as T + t (the offset's translation is added, not rotated) and its
rotate channels as: when Rm is a rotation about Y only (Projected, or Full on yaw-only poses) by yaw y:
rx' = rx, ry' = ry + y, rz' = atan2(sin rz, cos rz cos y) (+ 180 when cos y < 0); any other Rm: the rigid R Rm
(decomposed closest to the clip's own angles). Known difference: Maya's rotate channels after a Full match between
tilted poses (Rm not about Y) follow a rule not identified yet (rx' = rx + the first Euler angle of Rm holds; ry', rz'
differ from the rigid product); a yaw beyond 90 degrees with a tilted clip pose flips rx / rz by its own rule.
"""

import math

from mathutils import Euler, Matrix, Vector

IDENTITY = (1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0)
LOC, ROT = "location", "rotation_euler"
EPS = 1e-9


def maya_order(ob):
    from .. import axis_display
    mode = getattr(ob, "rotation_mode", 'XZY')
    if axis_display.on():
        return axis_display.ORDER_B2M.get(mode, "xyz")
    return mode.lower() if len(mode) == 3 else "xyz"


def _unit():
    """Blender units per Maya unit (Maya Units: 1)."""
    import bpy
    from . import units
    u = units.maya_unit(bpy.context.scene)
    return u if u else 1.0


def to_maya_pose(loc, rot):
    """Blender location / Euler (radians) -> Maya translate, rotate (degrees)."""
    from .. import axis_display
    u = _unit()
    t = axis_display.to_maya(tuple(v / u for v in loc))
    r = axis_display.to_maya(tuple(rot))
    return Vector(t), tuple(math.degrees(a) for a in r)


def from_maya_pose(t, r):
    from .. import axis_display
    u = _unit()
    return axis_display.from_maya(tuple(v * u for v in t)), axis_display.from_maya(tuple(math.radians(a) for a in r))


def rot_col(r, order):
    """Maya rotate (degrees, order) -> column-convention 3x3 (Maya's row-vector matrix transposed)."""
    return Euler([math.radians(a) for a in r], order.upper()).to_matrix()


def twist_y(m):
    q = m.to_quaternion()
    return math.degrees(2.0 * math.atan2(q.y, q.w))


def yaw_col(deg):
    return Matrix.Rotation(math.radians(deg), 3, 'Y')


def offset(pose_s, pose_d, mt, mr, order="xyz"):
    """offsetXform (16 floats, Maya row-major) matching pose_s onto pose_d; poses = (T Vector, rotate degrees)."""
    (ts, rs), (td, rd) = pose_s, pose_d
    cs, cd = rot_col(rs, order), rot_col(rd, order)
    if mr == 1:
        rm = cd @ cs.inverted()          # column form of Maya's row-vector R_s^-1 R_d
    elif mr == 2:
        rm = yaw_col(twist_y(cd) - twist_y(cs))
    else:
        rm = Matrix.Identity(3)
    if mt in (1, 2):
        t = td - rm @ ts                 # row vector T_s Rm_row = column Rm_col T_s
        if mt == 2:
            t.y = 0.0
    else:
        t = Vector((0.0, 0.0, 0.0))
    row = rm.transposed()
    out = []
    for i in range(3):
        out += [row[i][0], row[i][1], row[i][2], 0.0]
    out += [t.x, t.y, t.z, 1.0]
    return [0.0 if abs(v) < 1e-15 else v for v in out]


def is_identity(xf):
    return xf is None or all(abs(a - b) < 1e-12 for a, b in zip(xf, IDENTITY))


def apply(t, r, xf, order="xyz"):
    """The clip's offset object pose (Maya T, rotate degrees) with offsetXform ``xf`` applied (module notes)."""
    if is_identity(xf):
        return Vector(t), tuple(r)
    t2 = Vector(t) + Vector((xf[12], xf[13], xf[14]))
    row = Matrix(((xf[0], xf[1], xf[2]), (xf[4], xf[5], xf[6]), (xf[8], xf[9], xf[10])))
    rm = row.transposed()                # column form
    yaw_only = all(abs(v) < 1e-9 for v in (row[0][1], row[1][0], row[1][2], row[2][1])) and abs(row[1][1] - 1) < 1e-9
    if yaw_only and order == "xyz":
        y = math.degrees(math.atan2(-row[0][2], row[0][0]))
        rx, ry, rz = r
        c = math.cos(math.radians(y))
        z = math.degrees(math.atan2(math.sin(math.radians(rz)), math.cos(math.radians(rz)) * c))
        if c < 0.0:
            z = (z + 180.0 + 180.0) % 360.0 - 180.0
        if abs(rz) < EPS and abs(z) < 1e-9:
            z = 0.0
        return t2, (rx, ry + y, z)
    n = rm @ rot_col(r, order)
    e = n.to_euler(order.upper(), Euler([math.radians(a) for a in r], order.upper()))
    return t2, tuple(math.degrees(a) for a in e)
