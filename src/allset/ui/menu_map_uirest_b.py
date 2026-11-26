# SPDX-License-Identifier: GPL-3.0-or-later
"""menu_map additions of the uirest lane b (parity/ui): Maya menu path -> action, same forms as ``menu_map.MAP``
(menu_map merges this ``MAP`` after its own). No imports of menu_map here (it imports this module). Each path runs its
Maya command with its option window's settings (operators/uirest_b_ops.py, operators/option_windows_uirest_b.py)."""

PATHS = (
    "Modify/Convert/Polygons to Subdiv",
    "Modify/Convert/NURBS to Subdiv",
    "Modify/Convert/Subdiv to Polygons",
    "Surfaces/Align",
    "Surfaces/Stitch/Stitch Surface Points",
    "Surfaces/Surface Fillet/Freeform Fillet",
    "Modify/Asset/Publish Attributes",
    "Deform/Blend Shape#2/Swap",
    "nConstraint/Component",
    "nConstraint/Component to Component",
    "nConstraint/Force Field",
    "nConstraint/Point to Surface",
    "nConstraint/Slide on Surface",
    "nConstraint/Attract to Matching Mesh",
    "nConstraint/Disable Collision",
    "nConstraint/Exclude Collide Pairs",
    "nConstraint/Weld Adjacent Borders",
)

MAP = {path: ("allset.uirest_b_run", {"item": path}) for path in PATHS}
