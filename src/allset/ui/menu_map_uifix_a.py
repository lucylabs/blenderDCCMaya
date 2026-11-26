# SPDX-License-Identifier: GPL-3.0-or-later
"""menu_map additions of the uifix lane (modeling option windows): Maya menu path -> action, same forms as
``menu_map.MAP`` (menu_map merges this ``MAP`` after its own). No imports of menu_map here (it imports this module)."""

MAP = {
    # UV > Normal-Based: a plain click = the window's defaults (Keep Ratio on)
    "UV/Normal-Based": ("allset.uv_planar", {"axis": 'NORMAL', "keep_ratio": 'ON'}),
    # Platonic Solid: a plain click = the option window's defaults (GUI Maya 2027.3: Subdivisions 1; the
    # polyPlatonic command's own default is 0)
    "Create/Polygon Primitives/Platonic Solid": ("allset.create", {"kind": 'PLATONIC',
                                                                   "overrides": '{"subdivisions": 1}'}),
}
