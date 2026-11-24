# SPDX-License-Identifier: GPL-3.0-or-later
"""Scene axes in option windows.

Option windows and tool options read X / Y / Z as the axes the Channel Box shows. With the Up Axis preference Z
those are Blender's (Z up); with Y (DCC Workflows fork, axis_display) they are Maya's, which is the Y-up frame below.
Some kit code builds shapes in a Y-up frame (Y up, Z towards the front view): ``to_yup`` / ``from_yup`` turn a
Blender vector into that frame and back (always: a change of basis). ``OLD`` helpers convert option values saved
while the windows read X / Y / Z in the Y-up frame, so a saved choice keeps its result (an upright Axis Y becomes
Axis Z).

Y-up display: the same helpers turn what an option window shows (Maya axes) into the Blender-axis values its command
works on, at run time (``option_windows_spec.Window``); saved values are not rewritten. ``shown_default`` gives a
field's default in Maya axes (Axis Z = up reads Axis Y). Tool options read through ``tool_axis`` /
``tool_vector``. ``new_object`` gives a new object Maya's default rotate order.
"""

AXES = ("X", "Y", "Z")
VERSION = 3          # saved option values: 1 (no marker) = Y-up X / Y / Z, 2 = scene axes, 3 = also the aim /
                     # motion path vectors on the node's own axes (an object's Y-up reading before)


def to_yup(v):
    """Scene (x, y, z) -> the Y-up frame (x, z, -y)."""
    x, y, z = v
    return (x, z, -y)


def from_yup(v):
    """Y-up frame (x, y, z) -> scene (x, -z, y)."""
    x, y, z = v
    return (x, -z, y)


def signed_to_yup(axis, sign):
    """A scene axis with its sign ("Y", "+") -> the same direction in the Y-up frame (("Z", "-"))."""
    flip = {"+": "-", "-": "+"}
    if axis == "Y":
        return "Z", flip[sign]
    if axis == "Z":
        return "Y", sign
    return axis, sign


def signed_from_yup(axis, sign):
    """A Y-up frame axis with its sign -> the scene axis."""
    flip = {"+": "-", "-": "+"}
    if axis == "Y":
        return "Z", sign
    if axis == "Z":
        return "Y", flip[sign]
    return axis, sign


# --- option values saved with the Y-up reading -----------------------------------------------------------------------

def old_vector(values, name, kind="point"):
    """A saved vec3 ``name``: Y-up point / direction -> scene; ``kind`` "scale" swaps Y and Z only."""
    v = values.get(name)
    if not isinstance(v, (list, tuple)) or len(v) != 3:
        return
    values[name] = (v[0], v[2], v[1]) if kind == "scale" else from_yup(v)


def old_local_axis(values, name, inverse):
    """A saved Motion Path Front / Up axis read on the object's Y-up frame -> its own axis; the old Z (= local -Y)
    becomes Y with ``inverse`` switched."""
    v = values.get(name)
    if v == "Y":
        values[name] = "Z"
    elif v == "Z":
        values[name] = "Y"
        values[inverse] = not values.get(inverse, False)


def old_swap(values, a, b):
    """Two saved values that trade places (Y and Z check boxes, Y and Z axis choices)."""
    if a in values or b in values:
        va, vb = values.get(a), values.get(b)
        values.pop(a, None)
        values.pop(b, None)
        if vb is not None:
            values[a] = vb
        if va is not None:
            values[b] = va


def old_axis(values, name, labels=AXES):
    """A saved axis choice: Y-up Y (up) -> Z, Z (front) -> Y; ``labels`` = the window's X / Y / Z item names."""
    v = values.get(name)
    if v == labels[1]:
        values[name] = labels[2]
    elif v == labels[2]:
        values[name] = labels[1]


def old_plane(values, name):
    """A saved plane choice: Y-up XY (the front plane) -> XZ, XZ (the ground) -> XY; YZ stays."""
    v = values.get(name)
    if v in ("XY", "XZ"):
        values[name] = "XZ" if v == "XY" else "XY"


# --- Y-up display (DCC Workflows fork) ---------------------------------------------------------------------------

def yup():
    from .. import axis_display
    return axis_display.on()


def shown_default(old, value):
    """The default ``value`` of a field whose ``old`` converter reads scene (Blender) axes, as the window shows it
    with the Y-up display: the inverse of ``old`` (Axis Z -> Y, (0, 0, 1) -> (0, 1, 0), plane XY -> XZ)."""
    if not yup():
        return value
    if old is old_vector:
        return tuple(c + 0.0 for c in to_yup(value))
    values = {"v": value}
    old(values, "v")                      # the other converters are their own inverse (a Y / Z swap)
    return values["v"]


def tool_axis(letter):
    """(Blender axis letter, sign) of an X / Y / Z tool option: Maya's axis with the Y-up display (Y -> Z,
    Z -> -Y), else the letter itself."""
    from .. import axis_display
    return axis_display.blender_axis(letter) if yup() else (letter.upper(), 1)


def tool_vector(v):
    """A tool option vector on the shown axes -> Blender axes (Y-up display: Maya (x, y, z) -> (x, -z, y))."""
    return from_yup(v) if yup() else tuple(v)


def new_object(ob):
    """A new object starts with Maya's rotate order xyz (Y-up display: Blender 'XZY', axis_display); Z-up keeps
    Blender's default."""
    if ob is not None and yup() and getattr(ob, "rotation_mode", None) in ('XYZ', 'XZY', 'YXZ', 'YZX', 'ZXY', 'ZYX'):
        from .. import axis_display
        mode = axis_display.default_rotation_mode()
        if ob.rotation_mode != mode:
            e = tuple(ob.rotation_euler)
            ob.rotation_mode = mode
            if any(abs(c) > 1e-9 for c in e):    # keep the orientation (one-axis turns read the same in any order)
                from mathutils import Euler
                ob.rotation_euler = Euler(e, 'XYZ').to_matrix().to_euler(mode)
    return ob


def shown_label(ident):
    """How a scene-axis enum identifier reads with the Y-up display: "Z+" -> "Y+", "Y+" -> "Z-", "XY" -> "XZ",
    "Y" -> "Z"; anything else (and every identifier with Z up) unchanged."""
    if not yup():
        return ident
    if len(ident) == 2 and ident[0] in AXES and ident[1] in "+-":
        axis, sign = signed_to_yup(ident[0], ident[1])
        return axis + sign
    if ident in ("XY", "XZ", "YZ"):
        return {"XY": "XZ", "XZ": "XY", "YZ": "YZ"}[ident]
    if ident in ("Y", "Z"):
        return "Z" if ident == "Y" else "Y"
    return ident


def draw_axis_enum(layout, holder, prop, idents, text=None):
    """An enum whose identifiers are scene (Blender) axes, drawn as a row of buttons named in the shown axes (the
    stored value keeps its meaning whatever the Up Axis preference), sorted by the shown name."""
    row = layout.row(align=True)
    if text:
        row.label(text=text)
    for ident in sorted(idents, key=lambda i: (i == "NONE", shown_label(i)[:1], shown_label(i)[1:] == "-")):
        row.prop_enum(holder, prop, ident, text=shown_label(ident))
    return row
