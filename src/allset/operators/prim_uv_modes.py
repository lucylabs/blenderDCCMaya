# SPDX-License-Identifier: GPL-3.0-or-later
"""Create UVs choices besides the Create menu's layout (pure Python, no bpy).

The builders (prim_poly) lay out UVs like the Create menu's default option box: polyCube "Normalize Collectively and
Preserve Aspect Ratio" (createUVs 4), polyCylinder / polyCone "Normalize and Preserve Aspect Ratio" (3). The bare
``polyCube`` / ``polyCylinder`` / ``polyCone`` commands default to createUVs 3 (cube: Normalize Collectively) and 2
(cylinder / cone: Normalize), polyPlane 1 (0..1 both ways); ``apply`` turns the menu layout into those, face by
face, in the builders' face order.
Measured on Maya 2027 (parity scenarios 01, 03, 05, 31, 70, 72); other choices keep the menu layout.
"""

from .prim_poly import CAP_DV, CAP_R, CAP_V, SIDE_U, SIDE_V

# polyCube createUVs 3: the menu's side columns (u 0.125..0.375, 0.625..0.875) move out to the edges (0 / 1) with
# their cells, the middle column (0.375..0.625) becomes 0.33..0.6633 and the side columns' inner edges meet it
# (Maya 2027: 1 x 1 x 1 and 2 x 3 x 4 / 2 x 3 x 4 subdivisions)
CUBE_MENU_MID = (0.375, 0.625)
CUBE_COLLECTIVE_MID = (0.33, 0.6633333)
# createUVs 2: Maya's cap circles sit 1/532 to the right of the middle
CAP_SHIFT = 1.0 / 532.0


def _cube_u(u):
    lo, hi = CUBE_MENU_MID
    if abs(u - lo) < 1e-6:
        return CUBE_COLLECTIVE_MID[0]
    if abs(u - hi) < 1e-6:
        return CUBE_COLLECTIVE_MID[1]
    if u < lo:
        return u - 0.125
    if u > hi:
        return u + 0.125
    t = (u - lo) / (hi - lo)
    return CUBE_COLLECTIVE_MID[0] + (CUBE_COLLECTIVE_MID[1] - CUBE_COLLECTIVE_MID[0]) * t


def _cube(a, mesh):
    mesh.uvs = [[(_cube_u(u), v) for u, v in face] for face in mesh.uvs]


def _cylinder_roles(a, nfaces):
    """'S' side, 'B' bottom cap, 'T' top cap per face, in poly_cylinder's face order."""
    sx, sy, sc = a["subdivisionsAxis"], a["subdivisionsHeight"], a["subdivisionsCaps"]
    if sc == 0:
        return ["S"] * (sy * sx) + ["B", "T"]
    rings = (sc - 1) + (sy + 1) + (sc - 1)
    rim0, rim1 = sc - 1, sc - 1 + sy
    roles = []
    for q in range(rings - 1):
        roles += ["B" if q < rim0 else "S" if q < rim1 else "T"] * sx
    return roles + ["B"] * sx + ["T"] * sx


def _cylinder(a, mesh):
    roles = _cylinder_roles(a, len(mesh.faces))
    if len(roles) != len(mesh.faces):
        return
    k = 0.5 / CAP_R          # menu cap circle radius -> 0.5 across, 0.125 high
    out = []
    for role, face in zip(roles, mesh.uvs):
        if role == "S":
            out.append([((u - SIDE_U[0]) / (SIDE_U[1] - SIDE_U[0]),
                         0.25 + 0.5 * (v - SIDE_V[0]) / (SIDE_V[1] - SIDE_V[0])) for u, v in face])
        else:
            c_old, c_new = (CAP_V[0], 0.125) if role == "B" else (CAP_V[1], 0.875)
            # the cap's centre point sits on the circle's centre (the menu layout puts it CAP_DV lower)
            out.append([(0.5 + CAP_SHIFT, c_new) if abs(u - 0.5) < 1e-9 and abs(v - (c_old - CAP_DV)) < 1e-9 else
                        (0.5 + (u - 0.5) * k + CAP_SHIFT, c_new + (v - c_old) * k * 0.25) for u, v in face])
    mesh.uvs = out


def _cone(a, mesh):
    sx, sy = a["subdivisionsAxis"], a["subdivisionsHeight"]
    side, apex = (sy - 1) * sx, len(mesh.faces) - sx
    out = []
    for i, face in enumerate(mesh.uvs):
        shift = CAP_SHIFT if side <= i < apex else 0.0
        # menu: side fan and base circle 0.5 wide around u 0.5; Normalize: the whole width
        out.append([(0.5 + 2.0 * (u - 0.5) + shift, v) for u, v in face])
    mesh.uvs = out


def _plane(a, mesh):
    """polyPlane createUVs 1 (Normalization Off, the bare command's): 0..1 on both sides whatever the aspect."""
    w, h = a["width"], a["height"]
    big = max(w, h) or 1.0
    su, sv = (w / big) or 1.0, (h / big) or 1.0
    mesh.uvs = [[(u / su, v / sv) for u, v in face] for face in mesh.uvs]


# node type -> (createUVs value, layout function)
_MODES = {"polyCube": (3, _cube), "polyCylinder": (2, _cylinder), "polyCone": (2, _cone), "polyPlane": (1, _plane)}


def apply(node_type, a, mesh):
    """``mesh`` with the UV layout of ``a["createUVs"]`` where it isn't the menu's (in place; returns it)."""
    mode = _MODES.get(node_type)
    if mode is None or getattr(mesh, "uvs", None) is None or a.get("createUVs") != mode[0]:
        return mesh
    mode[1](a, mesh)
    return mesh
