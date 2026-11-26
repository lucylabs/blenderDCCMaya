# SPDX-License-Identifier: GPL-3.0-or-later
"""menu_map additions of the uirest lane c (parity/ui): Maya menu path -> action, same forms as ``menu_map.MAP``
(menu_map merges this ``MAP`` after its own). No imports of menu_map here (it imports this module).
Operators in operators/uirest_c_ops.py.

Run-time submenu items Maya builds (Render > Test Resolution's sizes, Set Current Character Set's sets / None /
Character Set Editor, Assign Existing Material's scene materials) are drawn by the kit's own menus
(ui/render_view.ALLSET_MT_test_resolution, operators/character_sets.ALLSET_MT_character_set_current,
operators/material.py): they are not menu_data paths, so they stay out of MAP."""

# nCloth > Paint Texture Properties: the properties Blender's cloth has a per-vertex group for (operators/fx_more.PAINT)
_NCLOTH_TEXTURE = {"Input Attract": 'INPUT_ATTRACT', "Stretch": 'STRETCH', "Compression": 'COMPRESSION',
                   "Bend": 'BEND', "Rest Length Scale": 'REST_LENGTH_SCALE'}

MAP = {
    "Select/Use Constraints...": "allset.uirest_c_selection_constraints",
    "Display/Animation/IK Handle Size...": "allset.uirest_c_ik_handle_size",
    "Windows/General Editors/Channel Control": "allset.uirest_c_channel_control",
    "Windows/General Editors/Namespace Editor": "allset.uirest_c_namespace_editor",
    "Mesh Tools/Paint Reduce Weights": "allset.uirest_c_paint_reduce_weights",
    "Mesh Tools/Paint Transfer Attributes": "allset.uirest_c_paint_transfer_weights",
    "nParticles/Paint Soft Body Weights Tool": "allset.uirest_c_paint_soft_body_weights",
    "Cache/GPU Cache/Refresh All...": "allset.uirest_c_gpu_cache_refresh",
    **{f"nCloth/Paint Texture Properties/{label}": ("allset.uirest_c_ncloth_paint_texture", {"attr": key})
       for label, key in _NCLOTH_TEXTURE.items()},
}
