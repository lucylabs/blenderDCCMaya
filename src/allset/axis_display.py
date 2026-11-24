# SPDX-License-Identifier: GPL-3.0-or-later
"""Y-up display (DCC Workflows fork): Blender keeps its Z-up data; everything the artist reads or types uses
Maya's axes.

Maya X = Blender X, Maya Y = Blender Z, Maya Z = -Blender Y (the change of basis C is +90 degrees about X,
``blender = C @ maya``). Conjugating a rotation by C keeps the order of the axis rotations and only renames them,
so for every rotate order:

    Maya rx, ry, rz = Blender euler.x, euler.z, -euler.y

provided Blender's ``rotation_mode`` is the Maya order with Y and Z swapped (``ORDER_M2B``: Maya xyz = 'XZY').
Scale has no sign: Maya sy = scale.z, sz = scale.y.

Scope: objects and a root joint's Translate (armature space). Other joints keep their bone axes (Maya joint axes
are not world axes either). Pure Python, no bpy: callers decide whether a node is an object or a bone.

State lives here (``on()``) and is set from the add-on preference ``display_up_axis`` (preferences.py).
"""

AXES = ("X", "Y", "Z")

# Maya channel index -> (Blender index, sign)
_ID = ((0, 1), (1, 1), (2, 1))
_VEC = ((0, 1), (2, 1), (1, -1))       # translate, rotate (with ORDER_M2B), directions
_SCALE = ((0, 1), (2, 1), (1, 1))

ORDER_M2B = {"xyz": 'XZY', "yzx": 'ZYX', "zxy": 'YXZ', "xzy": 'XYZ', "yxz": 'ZXY', "zyx": 'YZX'}
ORDER_B2M = {b: m for m, b in ORDER_M2B.items()}
MAYA_DEFAULT_ORDER = "xyz"

_state = {"yup": True}


def on():
    return _state["yup"]


def set_on(value):
    _state["yup"] = bool(value)


def channel_map(kind, maya_index):
    """(Blender index, sign) for Maya channel ``maya_index`` (0 / 1 / 2) of ``kind`` ('LOC' / 'ROT' / 'SCALE')."""
    if not on() or maya_index < 0:
        return maya_index, 1
    return (_SCALE if kind == "SCALE" else _VEC)[maya_index]


def maya_index(kind, blender_index):
    """Inverse of ``channel_map``: (Maya index, sign) for Blender component ``blender_index``."""
    if not on() or blender_index < 0:
        return blender_index, 1
    table = _SCALE if kind == "SCALE" else _VEC
    for m, (b, sign) in enumerate(table):
        if b == blender_index:
            return m, sign
    return blender_index, 1


def to_maya(v, kind="LOC"):
    """Blender (x, y, z) -> Maya-axis values: (x, z, -y) for vectors / rotations, (x, z, y) for scale."""
    if not on():
        return tuple(v)
    table = _SCALE if kind == "SCALE" else _VEC
    return tuple(v[b] * s for b, s in table)


def from_maya(v, kind="LOC"):
    """Maya-axis values -> Blender (x, y, z); the inverse of ``to_maya``."""
    if not on():
        return tuple(v)
    out = [0.0, 0.0, 0.0]
    table = _SCALE if kind == "SCALE" else _VEC
    for m, (b, s) in enumerate(table):
        out[b] = v[m] * s
    return tuple(out)


def axis_letter(blender_index):
    """The axis letter the artist sees for Blender axis ``blender_index`` (Y-up: Blender Y reads as Z)."""
    return AXES[maya_index("LOC", blender_index)[0]] if blender_index >= 0 else ""


def blender_axis(maya_letter):
    """(Blender axis letter, sign) for a Maya axis letter: 'Y' -> ('Z', 1), 'Z' -> ('Y', -1)."""
    b, s = channel_map("LOC", AXES.index(maya_letter.upper()))
    return AXES[b], s


def maya_order(rotation_mode):
    """Maya rotate order ('xyz' ...) shown for a Blender Euler ``rotation_mode``; None for quaternion / axis-angle."""
    if rotation_mode not in ORDER_B2M:
        return None
    return ORDER_B2M[rotation_mode] if on() else rotation_mode.lower()


def blender_order(maya):
    """Blender ``rotation_mode`` for Maya rotate order ``maya`` ('xyz' ...)."""
    maya = maya.lower()
    return ORDER_M2B[maya] if on() else maya.upper()


def default_rotation_mode():
    """``rotation_mode`` a new object gets: Maya's default rotate order xyz."""
    return blender_order(MAYA_DEFAULT_ORDER)


# --- cameras, lights, image planes: Maya's rest orientation --------------------------------------------------------
# A Maya camera / spot / directional / area light at rotate 0 0 0 looks down Maya -Z (= Blender +Y), a free image
# plane faces Maya +Z; Blender's look down / face their own -Z / +Z. The kit's Create menu makes them with Blender
# Rotate X +90 (operators/create.py LEVEL) and records that turn in ``REST_PROP``; with Y-up display their Maya
# rotation is the Blender one with the turn taken off: R_maya = C^-1 (R_blender Rx(-90)) C. Rotate orders whose first
# Blender axis is X (Maya xyz / xzy) give exactly euler.x - 90; the others go through the matrix (``shown_rotation`` /
# ``stored_rotation``). Limits: only objects carrying ``REST_PROP`` (cameras / lights the cmds look-alike, an import
# or Blender's Add menu made read Blender's orientation as before); the F-curves keep Blender's values (the Graph
# Editor shows Rotate X 90 more); the cmds look-alike's matrices (xform -q -ro, worldMatrix) don't apply it.
REST_PROP = "allset_rest_turn_x"       # object: Blender Rotate X (radians) that Maya counts as rotate 0


def rest_offset(ob):
    """Blender Rotate X (radians) of ``ob``'s rest orientation that Maya counts as rotate 0, else 0.0 (Y-up only)."""
    if not on():
        return 0.0
    try:
        v = ob.get(REST_PROP)
    except (AttributeError, TypeError):
        return 0.0
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def shown_rotation(euler, mode, offset):
    """Blender Euler components (``mode``) with the rest turn ``offset`` about X taken off."""
    if not offset:
        return list(euler)
    if mode[0] == 'X':
        return [euler[0] - offset, euler[1], euler[2]]
    from mathutils import Euler, Matrix
    m = Euler(euler, mode).to_matrix() @ Matrix.Rotation(-offset, 3, 'X')
    return list(m.to_euler(mode, Euler(euler, mode)))


def stored_rotation(shown, mode, offset, compat=None):
    """Inverse of ``shown_rotation``: the Blender Euler for the shown components."""
    if not offset:
        return list(shown)
    if mode[0] == 'X':
        return [shown[0] + offset, shown[1], shown[2]]
    from mathutils import Euler, Matrix
    m = Euler(shown, mode).to_matrix() @ Matrix.Rotation(offset, 3, 'X')
    return list(m.to_euler(mode, Euler(compat, mode)) if compat is not None else m.to_euler(mode))
