# SPDX-License-Identifier: GPL-3.0-or-later
"""menu_map additions of the uirest lane d (parity/ui): Maya menu path -> action, same forms as ``menu_map.MAP``
(menu_map merges this ``MAP`` after its own). No imports of menu_map here (it imports this module).

The Arnold main menu (MtoA 5.6.4 in GUI Maya 2027.3: menu_data ``mainArnoldMenu``, after Cache, as in Maya) on the
kit's Arnold layer (operators/arnold_menu.py, command_line/cmds_arnold_ops.py): Render, the lights, Flush Caches,
the Alembic / USD scene exports, RenderView and Light Editor. Its Licensing / Help / About items go online in Maya:
never mapped (greyed with a notice)."""

_NODE = "allset.arnold_create_node"
_FLUSH = "allset.arnold_flush_caches"

MAP = {
    "Arnold/Render": "allset.arnold_render",
    "Arnold/Open Arnold RenderView": "render.view_show",
    "Arnold/Scene Export/Export All to Alembic ..": ("wm.alembic_export", {"selected": False}),
    "Arnold/Scene Export/Export Selection to Alembic ..": ("allset.file_export_selection", {"export_type": 'ABC'}),
    "Arnold/Scene Export/Export All to USD ..": ("wm.usd_export", {"selected_objects_only": False}),
    "Arnold/Scene Export/Export Selection to USD ..": ("wm.usd_export", {"selected_objects_only": True}),
    **{f"Arnold/Lights/{label}": (_NODE, {"node_type": t}) for t, label in (
        ("aiAreaLight", "Area Light"), ("aiSkyDomeLight", "Skydome Light"), ("aiMeshLight", "Mesh Light"),
        ("aiPhotometricLight", "Photometric Light"), ("aiLightPortal", "Light Portal"),
        ("aiPhysicalSky", "Physical Sky"))},
    **{f"Arnold/Flush Caches/{label}": (_FLUSH, {"cache": cache}) for label, cache in (
        ("Textures", "textures"), ("Selected Textures", "selected_textures"), ("Skydome Lights", "skydome"),
        ("Quad Lights", "quads"), ("All", "flushall"))},
    "Arnold/Utilities/Light Editor": "allset.light_editor",
}
