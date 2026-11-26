# SPDX-License-Identifier: GPL-3.0-or-later
"""menu_map additions of the uirest lane e (parity/ui): Maya menu path -> action, same forms as ``menu_map.MAP``
(menu_map merges this ``MAP`` after its own). No imports of menu_map here (it imports this module).
Operators in operators/uirest_e_ops.py, option windows in operators/option_windows_uirest_e.py."""

_GE = "Graph Editor"

MAP = {
    # List > Bookmarks: the item makes the set, its option box asks for the name (Maya's Create Bookmark prompt)
    f"{_GE}/List/Bookmarks/Bookmark Current Objects": ("allset.uirest_e_bookmark", {"action": 'OBJECTS'}),
    f"{_GE}/List/Bookmarks/Bookmark Selected Curves": ("allset.uirest_e_bookmark", {"action": 'CURVES'}),
    # Script Editor: Rename Tab = the text's name (Maya's prompt); Save Script to Shelf = the kit's Add Button prompt on
    # the current user shelf with the Text Editor's script
    "Script Editor/Tabs/Rename Tab...": "allset.uirest_e_rename_tab",
    "Script Editor/File/Save Script to Shelf...": ("allset.shelf_add_button", {"from_text": True}),
}
