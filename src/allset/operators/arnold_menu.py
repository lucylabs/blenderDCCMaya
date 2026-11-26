# SPDX-License-Identifier: GPL-3.0-or-later
"""Arnold menu (Maya's main menu bar with MtoA loaded) and the Hypershade's Create > Arnold nodes, on the kit's
Arnold layer (command_line/cmds_arnold_ops.py, mtoa_api.py; Blender look: arnold_build.py).

- Arnold > Render: an F12 render with Cycles (the Arnold render settings are mapped onto Cycles first).
- Arnold > Lights > Area Light / Mesh Light / Photometric Light / Skydome Light / Light Portal / Physical Sky
  (mtoa.utils.createLocator / createMeshLight like MtoA; Physical Sky: a Skydome Light with an aiPhysicalSky on its
  colour).
- Arnold > Utilities > Flush Caches (Textures / Skydome Lights / Quads / All): nothing to flush in Blender.
- Arnold > Render Settings: makes the Arnold render-settings nodes (mtoa.core.createOptions) and shows Blender's
  render properties.
- Create > Arnold shader / texture / utility of any MtoA type (``allset.arnold_create_node``): shadingNode with the
  type's Hypershade flag; a shader also gets its shading group and goes on the selected objects (Assign New
  Material)."""

import bpy
from bpy.props import StringProperty

_SHADERS = ("aiStandardSurface", "aiStandardHair", "aiFlat", "aiLambert", "aiToon", "aiMixShader", "aiLayerShader",
            "aiTwoSided", "aiShadowMatte", "aiMatte", "aiCarPaint", "aiUtility", "aiWireframe", "aiAmbientOcclusion",
            "aiStandardVolume")
_TEXTURES = ("aiImage", "aiNoise", "aiCellNoise", "aiCheckerboard", "aiCurvature", "aiTriplanar", "aiPhysicalSky")
_UTILITIES = ("aiNormalMap", "aiBump2d", "aiBump3d", "aiRampRgb", "aiRampFloat", "aiColorCorrect", "aiRange",
              "aiClamp", "aiLayerRgba", "aiComposite", "aiFacingRatio", "aiUserDataColor", "aiUserDataFloat",
              "aiMultiply", "aiAdd", "aiSubtract", "aiDivide")
_LIGHTS = (("aiAreaLight", "Area Light"), ("aiMeshLight", "Mesh Light"), ("aiPhotometricLight", "Photometric Light"),
           ("aiSkyDomeLight", "Skydome Light"), ("aiLightPortal", "Light Portal"), ("aiPhysicalSky", "Physical Sky"))


def _cmds():
    from ..command_line import cmds_shim
    return cmds_shim


def _api():
    from ..command_line import mtoa_api
    return mtoa_api


class ALLSET_OT_arnold_create_node(bpy.types.Operator):
    """Create an Arnold node (Hypershade Create > Arnold, Arnold > Lights)"""
    bl_idname = "allset.arnold_create_node"
    bl_label = "Create Arnold Node"
    bl_options = {'REGISTER', 'UNDO'}

    node_type: StringProperty(name="Node Type", default="aiStandardSurface")

    def execute(self, context):
        from ..command_line import arnold_data as ad, cmds_arnold_ops as ops
        t = self.node_type
        cmds = _cmds()
        try:
            ops.set_loaded(True)
            if t == "aiMeshLight":
                _api().createMeshLight()
            elif t == "aiPhysicalSky":
                dome, _tr = _api().createLocator("aiSkyDomeLight", asLight=True)
                sky = cmds.shadingNode("aiPhysicalSky", asTexture=True)
                cmds.connectAttr(sky + ".outColor", dome.rsplit("|", 1)[-1] + ".color")
            elif ad.is_type(t) and ad.is_light(t):
                _api().createLocator(t, asLight=True)
            elif ad.is_type(t):
                kind = ad.list_kind(t) or "utility"
                flag = {"shader": "asShader", "texture": "asTexture"}.get(kind, "asUtility")
                targets = [o.name for o in context.selected_objects if o.type in {'MESH', 'SURFACE'}]
                node = cmds.shadingNode(t, **{flag: True})
                if kind == "shader":
                    sg = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name=node + "SG")
                    cmds.connectAttr(node + ".outColor", sg + ".surfaceShader")
                    if targets:
                        cmds.sets(*targets, e=True, forceElement=sg)
            else:
                self.report({'ERROR'}, f"Unknown Arnold node type: {t}")
                return {'CANCELLED'}
        except RuntimeError as ex:
            self.report({'ERROR'}, str(ex))
            return {'CANCELLED'}
        return {'FINISHED'}


class ALLSET_OT_arnold_flush_caches(bpy.types.Operator):
    """Arnold > Utilities > Flush Caches: Blender keeps no Arnold texture / skydome / quad caches"""
    bl_idname = "allset.arnold_flush_caches"
    bl_label = "Flush Caches"
    bl_options = {'REGISTER'}

    cache: StringProperty(name="Cache", default="flushall")

    def execute(self, context):
        _cmds().arnoldFlushCache(**{self.cache: True})
        return {'FINISHED'}


class ALLSET_OT_arnold_render_settings(bpy.types.Operator):
    """Arnold render settings: makes defaultArnoldRenderOptions and its driver / filter and uses Cycles"""
    bl_idname = "allset.arnold_render_settings"
    bl_label = "Arnold Render Settings"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        from ..command_line import cmds_arnold_ops as ops
        ops.set_loaded(True)
        _api().createOptions()
        cmds = _cmds()
        cmds.setAttr("defaultRenderGlobals.currentRenderer", "arnold", type="string")
        from . import arnold_build
        arnold_build.build_render()
        return {'FINISHED'}


class ALLSET_OT_arnold_render(bpy.types.Operator):
    """Arnold > Render: renders the current frame with Cycles and the Arnold render settings"""
    bl_idname = "allset.arnold_render"
    bl_label = "Render"
    bl_options = {'REGISTER'}

    def execute(self, context):
        bpy.ops.allset.arnold_render_settings()
        return bpy.ops.render.render('INVOKE_DEFAULT')


def _create_items(layout, types):
    for t in types:
        layout.operator(ALLSET_OT_arnold_create_node.bl_idname, text=t).node_type = t


class ALLSET_MT_arnold_lights(bpy.types.Menu):
    bl_label = "Lights"
    bl_idname = "ALLSET_MT_arnold_lights"

    def draw(self, context):
        for t, label in _LIGHTS:
            self.layout.operator(ALLSET_OT_arnold_create_node.bl_idname, text=label).node_type = t


class ALLSET_MT_arnold_shaders(bpy.types.Menu):
    bl_label = "Shaders"
    bl_idname = "ALLSET_MT_arnold_shaders"

    def draw(self, context):
        _create_items(self.layout, _SHADERS)


class ALLSET_MT_arnold_textures(bpy.types.Menu):
    bl_label = "Textures"
    bl_idname = "ALLSET_MT_arnold_textures"

    def draw(self, context):
        _create_items(self.layout, _TEXTURES)


class ALLSET_MT_arnold_utilities_create(bpy.types.Menu):
    bl_label = "Utilities"
    bl_idname = "ALLSET_MT_arnold_utilities_create"

    def draw(self, context):
        _create_items(self.layout, _UTILITIES)


class ALLSET_MT_arnold_utilities(bpy.types.Menu):
    bl_label = "Utilities"
    bl_idname = "ALLSET_MT_arnold_utilities"

    def draw(self, context):
        layout = self.layout
        for cache, label in (("textures", "Flush Texture Cache"), ("skydome", "Flush Skydome Lights Cache"),
                             ("quads", "Flush Quad Lights Cache"), ("flushall", "Flush All Caches")):
            layout.operator(ALLSET_OT_arnold_flush_caches.bl_idname, text=label).cache = cache


class ALLSET_MT_arnold(bpy.types.Menu):
    """Arnold for Maya's main menu (MtoA): render, lights, Arnold shaders, utilities"""
    bl_label = "Arnold"
    bl_idname = "ALLSET_MT_arnold"

    def draw(self, context):
        layout = self.layout
        layout.operator(ALLSET_OT_arnold_render.bl_idname, text="Render")
        layout.operator(ALLSET_OT_arnold_render_settings.bl_idname, text="Render Settings")
        layout.separator()
        layout.menu(ALLSET_MT_arnold_lights.bl_idname)
        layout.menu(ALLSET_MT_arnold_shaders.bl_idname)
        layout.menu(ALLSET_MT_arnold_textures.bl_idname)
        layout.menu(ALLSET_MT_arnold_utilities_create.bl_idname, text="Shading Utilities")
        layout.separator()
        layout.menu(ALLSET_MT_arnold_utilities.bl_idname)


classes = (ALLSET_OT_arnold_create_node, ALLSET_OT_arnold_flush_caches, ALLSET_OT_arnold_render_settings,
           ALLSET_OT_arnold_render, ALLSET_MT_arnold_lights, ALLSET_MT_arnold_shaders, ALLSET_MT_arnold_textures,
           ALLSET_MT_arnold_utilities_create, ALLSET_MT_arnold_utilities, ALLSET_MT_arnold)
