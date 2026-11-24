"""Maya surface shaders that are a node set-up in Blender (Ramp Shader, Layered Shader, Surface Shader, Use
Background): Hypershade Create and the shelf make them (a material of that Maya type built from Blender nodes); the
tooltip and the Help Line say how Blender builds them, and the command line's shadingNode makes them too."""

from importlib import import_module

import bpy

import kit

menu_map = import_module(kit.MODULE + ".ui.menu_map")
menu_sets = import_module(kit.MODULE + ".ui.menu_sets")
notices = import_module(kit.MODULE + ".ui.notices")
shelf = import_module(kit.MODULE + ".ui.shelf")
hs = import_module(kit.MODULE + ".ui.hypershade")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

HS = "Hypershade/Create/Materials/"
SETUPS = {"Ramp Shader": ("rampShader", "Ramp Material", ("Layer Weight", "Color Ramp", "Base Color")),
          "Layered Shader": ("layeredShader", "Layered Material", ("Mix Shader",)),
          "Surface Shader": ("surfaceShader", "Surface Material", ("Emission",)),
          "Use Background": ("useBackground", "Use Background", ("Holdout", "Shadow Catcher"))}


def test_hypershade_items_make_the_maya_type():
    paths = {p for p, _it in menu_sets.iter_items()}
    for label, (maya_type, _b, words) in SETUPS.items():
        path = HS + label
        assert path in paths, path
        assert menu_map.spec(path) is not None, f"{path} is mapped"
        assert menu_map.MAP[path] == ("allset.hs_create", {"kind": maya_type}), path
        sub, line = notices.NOTICES[path]
        assert sub.startswith("Shader Editor"), (path, sub)
        assert all(w in line for w in words), (path, line)
        tip = notices.tooltip(path, True)
        assert "(greyed)" not in tip and line in tip, tip
    # the Create pane lists them in their place among Maya's surface shaders
    labels = [label for label, _p in hs.create_items('SURFACE')]
    assert "New Material" not in labels and all(lab in labels for lab in SETUPS), labels


def test_shelf_buttons_make_the_maya_type():
    buttons = {label: action for _i, label, action, _icon in shelf.all_buttons("Rendering")}
    for label, (maya_type, button, _w) in SETUPS.items():
        assert buttons[button] == ("allset.shelf_material", {"kind": maya_type}), (button, buttons[button])
        assert shelf.button_notice("Rendering", button) == notices.NOTICES[HS + label], button
    for kind, maya_type in (("Standard Surface", "standardSurface"), ("OpenPBR Surface", "openPBRSurface"),
                            ("Lambert", "lambert"), ("Blinn", "blinn"), ("Phong", "phong"), ("Phong E", "phongE"),
                            ("Anisotropic", "anisotropic")):
        assert buttons[f"{kind} Material"] == ("allset.shelf_material", {"kind": maya_type}), kind


def test_shading_node_makes_the_maya_type():
    material = import_module(kit.MODULE + ".operators.material")
    for _label, (maya_type, _b, _w) in SETUPS.items():
        name = cmds.shadingNode(maya_type, asShader=True)
        assert material.maya_type(bpy.data.materials[name]) == maya_type, (maya_type, name)
