# SPDX-License-Identifier: GPL-3.0-or-later
"""menu_map additions of the uifix lane (window / editor items and Adjust Last Operation boxes): Maya menu path ->
action, same forms as ``menu_map.MAP`` (menu_map merges this ``MAP`` after its own). No imports of menu_map here (it
imports this module).

Run-time submenu items Maya builds (Render > Test Resolution's sizes, Set Current Character Set's sets / None /
Character Set Editor) are not here: the kit draws those submenus itself (ui/render_view.ALLSET_MT_test_resolution,
operators/character_sets.ALLSET_MT_character_set_current) and keeps MAP to menu_data paths."""

MAP = {
    # Maya PlaybackRangePrefs: Preferences on the Time Slider category (ui/maya_prefs.py)
    "Playback/Set Range to/Preferences": ("allset.maya_preferences", {"category": 'TIME_SLIDER'}),
    # Display > Show / Hide manipulators: the 3D Views' camera / light gizmos (operators/uifix_d_ops.py)
    "Display/Show/Camera Manipulators": ("allset.manipulators_display", {"kind": 'CAMERA', "show": True}),
    "Display/Hide/Camera Manipulators": ("allset.manipulators_display", {"kind": 'CAMERA', "show": False}),
    "Display/Show/Light Manipulators": ("allset.manipulators_display", {"kind": 'LIGHT', "show": True}),
    "Display/Hide/Light Manipulators": ("allset.manipulators_display", {"kind": 'LIGHT', "show": False}),
    "Windows/General Editors/Viewport": "allset.viewport_window",
    # Windows > UI Elements (the kit's ALLSET_MT_ui_elements draws these paths)
    "Windows/UI Elements/Range Slider": "allset.range_slider_toggle",
    "Windows/UI Elements/Show All UI Elements": ("allset.ui_elements", {"action": 'SHOW_ALL'}),
    "Windows/UI Elements/Restore UI Elements": ("allset.ui_elements", {"action": 'RESTORE'}),
    # Relationship / Rendering editors on the Properties panels with the same job (ui/notices.py says which)
    "Windows/Relationship Editors/Dynamic Relationships": ("allset.open_editor", {"ui_type": 'PROPERTIES',
                                                                                  "tab": 'PHYSICS'}),
    "Windows/Relationship Editors/Deformer Sets": ("allset.open_editor", {"ui_type": 'PROPERTIES', "tab": 'DATA',
                                                                          "search": "Vertex Groups"}),
    "Windows/Rendering Editors/Rendering Flags": ("allset.open_editor", {"ui_type": 'PROPERTIES', "tab": 'OBJECT',
                                                                         "search": "Visibility"}),
    # tools on the kit's hair / sculpt brushes (operators/menu_items.py)
    "nHair/Scale Hair Tool": ("allset.groom_brush", {"brush": "Grow/Shrink"}),
    "Surfaces/Sculpt Geometry Tool": ("allset.sculpt_tool", {"brush": "Draw"}),
    # Maya AlembicHelp: the Alembic page of the Blender manual (the Cache > Alembic Cache notice says so)
    "Cache/Alembic Cache/About Alembic...": ("wm.url_open", {
        "url": "https://docs.blender.org/manual/en/5.2/files/import_export/alembic.html"}),
}
