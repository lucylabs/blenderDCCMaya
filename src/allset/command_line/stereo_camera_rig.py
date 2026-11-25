# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's stereo camera Python API, the part Create > Cameras > Stereo Camera runs: what ``from maya.app.stereo import
stereoCameraRig`` gives a script in the kit (Script Editor ``runner`` rewrites that import to this module).

``createStereoCameraRig()`` (Maya's default rig, values from Maya 2027.3): ``stereoCamera`` (a stereoRigTransform with
the centre camera shape ``stereoCameraCenterCamShape``, a stereoRigCamera: an Empty here, the kit's level start of a
camera can't be nested) and its children ``stereoCameraLeft`` / ``stereoCameraRight`` (cameras half the interaxial
separation, 6.35 cm, to either side): Blender cameras with the ``camera`` command's defaults; the rig is selected. Returns [rig, left, right]. Blender's own
stereoscopy (Output > Stereoscopy) is left as it is: the left / right cameras can be rendered like any camera.
"""

import bpy

RIG_TYPE, CENTER_TYPE = "stereoRigTransform", "stereoRigCamera"
INTERAXIAL_CM = 6.35        # Maya's stereoRigCamera interaxialSeparation


def _cmds():
    from . import cmds_shim
    return cmds_shim


def _camera(name, shape_suffix):
    shim = _cmds()
    made = shim.camera()
    ob = shim._object(made[0])
    shim.set_name(ob, name, shape=False)
    ob.data.name = ob.name + shape_suffix
    return ob


def createStereoCameraRig(rigName="StereoCamera"):
    """Create > Cameras > Stereo Camera: the rig and its left / right cameras; returns their names."""
    if rigName not in ("StereoCamera", "", None):
        raise RuntimeError(f"createStereoCameraRig: the kit has Maya's default rig only (not {rigName})")
    from . import cmds_r11b_ops
    from ..operators import units
    shim = _cmds()
    unit = units.maya_unit(bpy.context.scene)
    root = cmds_r11b_ops._empty("stereoCamera", CENTER_TYPE, name="stereoCamera", display='ARROWS')
    root["allset_node_type"] = RIG_TYPE
    root["allset_shape_name"] = root.name + "CenterCamShape"
    out = [root.name]
    for side, sign in (("Left", -1.0), ("Right", 1.0)):
        cam = _camera(root.name + side, "Shape")
        mw = cam.matrix_world.copy()
        cam.parent = root
        cam.matrix_world = mw
        cam.location = (sign * INTERAXIAL_CM / 2.0 * unit, 0.0, 0.0)
        out.append(cam.name)
    shim._view_layer()
    shim._select_only([root])
    return out
