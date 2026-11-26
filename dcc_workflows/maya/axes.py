# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya Y-up <-> Blender Z-up conversion.

Maya X = Blender X, Maya Y = Blender Z, Maya Z = -Blender Y.
The change of basis is a 90 degree rotation about X, so lengths and handedness are kept.
"""

from mathutils import Euler, Matrix, Vector

# blender_vec = M @ maya_vec
M = Matrix(((1.0, 0.0, 0.0),
            (0.0, 0.0, -1.0),
            (0.0, 1.0, 0.0)))
M_INV = M.transposed()

# Maya's default rotate order "xyz" (X applied first) about Maya axes equals
# Blender rotation_mode 'XZY' with euler = (rx, -rz, ry).
MAYA_XYZ_EQUIV = 'XZY'


def to_blender(v):
    return M @ Vector(v)


def to_maya(v):
    return M_INV @ Vector(v)


def object_rotation_matrix(obj):
    mode = obj.rotation_mode
    if mode == 'QUATERNION':
        return obj.rotation_quaternion.to_matrix()
    if mode == 'AXIS_ANGLE':
        angle, *axis = obj.rotation_axis_angle
        return Matrix.Rotation(angle, 3, Vector(axis))
    return obj.rotation_euler.to_matrix()


def maya_rotation(obj):
    """Rotation (rx, ry, rz) in radians, Maya axes, Maya 'xyz' order."""
    if obj.rotation_mode == MAYA_XYZ_EQUIV:
        e = obj.rotation_euler
        return Vector((e.x, e.z, -e.y))
    rm = M_INV @ object_rotation_matrix(obj) @ M
    return Vector(rm.to_euler('XYZ'))


def set_maya_rotation(obj, rot):
    rx, ry, rz = rot
    if obj.rotation_mode == MAYA_XYZ_EQUIV:
        obj.rotation_euler = (rx, -rz, ry)
        return
    rb = M @ Euler((rx, ry, rz), 'XYZ').to_matrix() @ M_INV
    mode = obj.rotation_mode
    if mode == 'QUATERNION':
        obj.rotation_quaternion = rb.to_quaternion()
    elif mode == 'AXIS_ANGLE':
        axis, angle = rb.to_quaternion().to_axis_angle()
        obj.rotation_axis_angle = (angle, *axis)
    else:
        obj.rotation_euler = rb.to_euler(mode, obj.rotation_euler)


def maya_scale(obj):
    s = obj.scale
    return Vector((s.x, s.z, s.y))


def set_maya_scale(obj, sc):
    obj.scale = (sc[0], sc[2], sc[1])
