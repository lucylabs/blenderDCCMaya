# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya option windows of the Mesh Display menu: Set Vertex Normal, Average, Set to Face, Apply Color.

Fields and default values match the Maya option windows.
"""

import bpy

from .option_windows import F, Window
from .option_windows_display import FColor


def _run_set_normal(context, v):
    x, y, z = v["x"], v["y"], v["z"]
    return bpy.ops.allset.set_vertex_normal('EXEC_DEFAULT', x=x, y=y, z=z)


def _run_average(context, v):
    return bpy.ops.allset.average_normals('EXEC_DEFAULT', distance=v["distance"],
                                          allow_zero=v["zero"] == "Allow zero normals", replace=v["replace"])


def _run_to_face(context, v):
    # Match face normal = the normals are set as user normals (locked); Unlock vertex face normals = unlocked
    return bpy.ops.allset.set_to_face_normal('EXEC_DEFAULT', user_normal=v["mode"] == "Match face normal")


_OPS = {"Replace color": 'REPLACE', "Add color": 'ADD', "Subtract color": 'SUBTRACT', "Remove color": 'REMOVE'}
_OLD_OPS = {"Replace": 'REPLACE', "Add": 'ADD', "Subtract": 'SUBTRACT', "Remove": 'REMOVE'}   # saved before 2027 labels


def _run_apply_color(context, v):
    op = _OPS.get(v["operation"]) or _OLD_OPS.get(v["operation"], 'REPLACE')
    return bpy.ops.allset.apply_color('EXEC_DEFAULT', operation=op, color=v["color"],
                                      alpha=v["alpha"])


_BLENDS = ("Overwrite", "Add", "Subtract", "Multiply", "Divide", "Average", "Don't overwrite")   # 0-6


def _run_prelight(context, v):
    return bpy.ops.allset.prelight('EXEC_DEFAULT', use_options=True, color_blending=_BLENDS.index(v["color_blending"]),
                                   alpha_blending=_BLENDS.index(v["alpha_blending"]), scale_rgba=v["scale_rgba"],
                                   clamp_min=v["clamp_min"], min_rgba=v["min_rgba"], clamp_max=v["clamp_max"],
                                   max_rgba=v["max_rgba"])


class FApplyColor(FColor):
    """Apply Color's colour: Maya stores the value as is (0.5 grey, any float)."""

    def __init__(self):
        super().__init__("color", "Color value:", (0.5, 0.5, 0.5))


WINDOWS = [
    # Mesh Display > Set Vertex Normal (default: 1, 0, 0)
    Window("set_vertex_normal", "Set Vertex Normal Options", "Set Normal", ("allset.set_vertex_normal", {}), [
        F("x", "X value:", "float", 1.0), F("y", "Y value:", "float", 0.0), F("z", "Z value:", "float", 0.0),
    ], _run_set_normal, paths=("Mesh Display/Set Vertex Normal",)),
    # Mesh Display > Average (default: prenormalize, no zero normals, distance 0.1)
    Window("average_normals", "Average Normals Options", "Average Normals", ("allset.average_normals", {}), [
        F("distance", "Grouping threshold:", "float", 0.1, lo=0.0, hi=10.0),
        F("zero", "Zero length handling:", "enum", "Replace zero normals by:",
          items=("Allow zero normals", "Replace zero normals by:")),
        F("replace", "", "vec3", (1.0, 0.0, 0.0)),
    ], _run_average, paths=("Mesh Display/Average",),
        enabled=lambda values, name: name != "replace" or values["zero"] != "Allow zero normals",
        missing=("Normal lengths: Normalize after averaging / Do not normalize (Blender's normals are unit length: "
                 "the same direction as Normalize before averaging)",)),
    # Mesh Display > Set to Face (default: user normal off)
    Window("set_to_face", "Set To Face Normal Options", "Set To Face", ("allset.set_to_face_normal", {}), [
        F("mode", "Create vertex face normals:", "enum", "Unlock vertex face normals",
          items=("Unlock vertex face normals", "Match face normal")),
    ], _run_to_face, paths=("Mesh Display/Set to Face",)),
    # Mesh Display > Apply Color (default: Replace, all channels, 0.5 grey, alpha 1)
    Window("apply_color", "Apply Color Options", "Apply Color", ("allset.apply_color", {}), [
        F("operation", "Operation:", "enum", "Replace color", items=tuple(_OPS)),
        FApplyColor(),
        F("alpha", "Alpha:", "float", 1.0, lo=0.0, hi=1.0),
    ], _run_apply_color, paths=("Mesh Display/Apply Color",),
        missing=("Effect: Individual channels (Red / Green / Blue / Alpha each on its own)",)),
    # Mesh Display > Prelight (Maya) (values = the vertexBakeSet node's defaults)
    Window("prelight", "Prelight Options", "Prelight", ("allset.prelight", {}), [
        F("scale_rgba", "Sample scale factor:", "float", 1.0, lo=0.0, hi=10.0),
        F("clamp_min", "", "bool", False, text="Clamp minimum RGBA value"),
        F("min_rgba", "Miniumum:", "float4", (0.0, 0.0, 0.0, 0.0)),
        F("clamp_max", "", "bool", False, text="Clamp maximum RGBA value"),
        F("max_rgba", "Maximum:", "float4", (1.0, 1.0, 1.0, 1.0)),
        F("color_blending", "Color blending:", "enum", "Overwrite", items=_BLENDS),
        F("alpha_blending", "Alpha blending:", "enum", "Overwrite", items=_BLENDS),
    ], _run_prelight, paths=("Mesh Display/Prelight (Maya)",),
        enabled=lambda values, name: ((name != "min_rgba" or values["clamp_min"])
                                      and (name != "max_rgba" or values["clamp_max"])),
        # the kit bakes with a Cycles diffuse bake of the whole mesh (shading group lighting, not alpha)
        missing=("Sample selected faces only", "Sample using face normals",
                 "Compute shadow maps / Force shadow map usage on lights / Reuse computed shadow maps",
                 "Ignore mapped channels on surface shaders", "Sample incoming illumination", "Displace geometry",
                 "Ignore double sided", "Store shared values")),
]
