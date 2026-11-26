# Y-up display in the kit fork: inventory and contract

Root: `kit/src/allset`. Blender data stays Z-up; with the preference **Up Axis = Y** (`display_up_axis`, default 'Y')
everything the artist reads or types uses Maya axes. With **Up Axis = Z** the kit must behave exactly as upstream.

## The contract (already implemented, do not change its behaviour)
- `axis_display.py` (bpy-free): `on()`, `channel_map(kind, maya_i) -> (blender_i, sign)`, `maya_index(kind, blender_i)`,
  `to_maya(v, kind)`, `from_maya(v, kind)`, `axis_letter(blender_i)`, `blender_axis(maya_letter) -> (letter, sign)`,
  `maya_order(rotation_mode)`, `blender_order(maya)`, `default_rotation_mode()`, tables `ORDER_M2B` / `ORDER_B2M`.
- Mapping: Maya X = Blender X, Maya Y = Blender Z, Maya Z = -Blender Y. Translate/Rotate: tx,ty,tz = loc.x, loc.z, -loc.y;
  rx,ry,rz = eul.x, eul.z, -eul.y (exact for EVERY rotate order when Blender rotation_mode = Maya order with Y/Z swapped:
  xyz->XZY, yzx->ZYX, zxy->YXZ, xzy->XYZ, yxz->ZXY, zyx->YZX). Scale: sx,sy,sz = s.x, s.z, s.y (no sign).
- Scope: objects. Pose bones (joints) keep bone axes; a root joint's Translate is armature space and IS remapped.
- `ui/cb_keys.py`: `MAIN` stays the static Blender table. `channel_path(key, ob=None)` returns the remapped Blender
  (path, index, kind) for objects (ob None = object); `channel_sign(key, ob=None)`; `yup_node(ob)`. `is_locked` /
  `set_locked` use the mapped index. ALWAYS pass the node to `channel_path` / `channel_sign` when you have it.
- `ui/cb_values.py`: `get_value` / `set_value` apply index + sign (incl. quaternion nodes via
  `rotation_display.shown_order(node)` = 'XZY' for Y-up objects, and root joints via `_root_translate_shown`).
  `keyframe`, `fcurve`, `channel_fcurves`, `driver`, `channel_state` pass the node.
- `preferences.py`: `display_up_axis`, `apply_up_axis()`, `UP_AXIS_HOOKS` (append a zero-arg function to clear any
  cache that depends on the axes; it runs when the preference changes).

## Remaining places (from the full inventory, file:line approximate)
### A. Channel Box rest, Graph Editor, Attribute Editor
- ui/cb_slider.py:83 `node_axes` builds axis[index]=1: needs index + sign (Translate Z drags along -Y).
- ui/cb_panel.py:256/262 "Rotation mode"/"Rotate Order XYZ" labels: show Maya order, set `default_rotation_mode()`.
- ui/cb_panel.py:84-95 and operators/joint_edit.py:282-299: edit-mode joint Translate (armature space): remap + sign.
- ui/cb_menus.py:280-296 `cb_rotate_order`: Blender enum names -> Maya orders via table.
- ui/cb_inputs.py:291-310: constraint channels from use_x/use_y/use_z: swap y/z.
- Callers of channel_path that only need the index (pass the node): operators/anim_layers.py:247, anim_layers_204.py:247,
  anim_layer_members.py:142, key_scope.py:86, character_sets.py:156 (and :63 iterates MAIN), driven_key_channels.py:191
  (`Chan.get()` reads raw values: apply sign).
- ui/attribute_fields.py:150 NumericField(ob, data_path, component) writes raw: route through set_value or remap.
- ui/graph_channels.py: :60 `_maya_names`, :77-93 `attr_label` (location[1] must read "Translate Z"), :102 `attr_color`,
  :308 key lookup by index, :347 `maya_order` sort by Maya index. operators/graph_keys.py:585 AUTO_RGB curve colours
  (location[1] must be blue, location[2] green: use USER colours when Y-up). Register a UP_AXIS_HOOK for caches.
- ui/ae_rows.py:80-90 raw vector rows (Maya order), :95 World Rotate Pivot X/Y/Z, :106-112 limit rows (reorder; Maya
  Z min/max = -(Blender Y max/min)). ui/ae_layout.py:54/238 Rotate Order enum -> Maya orders; :56 Pivot Offset
  (delta_location) remap.
- Known inexact: Graph Editor curves of Translate Z / Rotate Z are the Blender Y curves drawn by C (shown negated).
### B. Commands and typed coordinates
- command_line/cmds_shim.py: :349 move (world vector), :369 rotate, :383 scale, :472 xform (t, ro, s, m, ws, bb, rp, piv),
  :420 bounding_box (Maya zmin = -Blender ymax), :427 pivot_object_space, :446 `_euler_deg`, :559 ROTATE_ORDERS (getAttr
  ro :692, setAttr :723), :589/:600 to_internal/from_internal (also F-curve values: apply sign), :669-690 worldMatrix /
  matrix (C^-1 M C).
- command_line/cmds_anim.py:98 `_internal_value`, :116 refresh, :141 insert_key: index + sign.
- command_line/cmds_constraints.py:47-52, :107-113; cmds_rig_common.py:163-172 `_channel_values`; cmds_joints.py:21;
  cmds_poly.py:177 (extrude world translate): `enumerate("xyz")` letter->index needs the map.
- New objects created by commands: rotation_mode = `axis_display.default_rotation_mode()`.
- ui/input_line.py:154-205 Status Line Abs/Rel X/Y/Z (objects and components): index + sign.
- option_windows_edit.py:218-222 Duplicate Special translate/rotate/scale vectors (applied by duplicate.py:449).
- option_windows_basic.py:297-303 parent constraint tx..rz checkboxes and `_CON_AXES`: swap y/z.
- ui/connection_editor.py:32 Maya long name -> (path, index, kind): use the mapped index for objects.
### C. Viewport, manipulators, creation, option windows
- ui/view_furniture_geometry.py:161 `triad`, ui/view_furniture_draw.py:207-215 `_triad_plan` (+ :245 theme colours):
  Y-up: Blender Z drawn as "y" (green), -Blender Y drawn as "z" (blue). ViewCube faces/labels and camera names are
  already Maya-correct: no change. Update the docstring in ui/view_furniture.py:16-18.
- ui/manipulator.py:80 MAYA_AXIS / axis_colours, :499/:507 colouring, :72-74 planes: Blender 'Y' -> blue, 'Z' -> green.
  ui/manipulator_frame.py:196-201 `_axis_rot`: world/parent arrow for Blender Y points -Y (Maya +Z). ui/universal_manip.py
  :237-270 colours. (extrude/smart_extrude/uv manipulators are local/UV: leave.)
- Transform modal X/Y/Z keys (keymap/ic_5_2.py:3739-3744 data): patch via keymap/maya_patches_manip.py so pressing Y
  constrains Blender Z and Z constrains Blender Y (only when Y-up).
- Creation: set rotation_mode = default_rotation_mode() for new objects: operators/create.py `create` (:125),
  prim_history; leave bones. Places forcing 'XYZ': mesh_maya.py:58, turntable.py:99, image_plane.py:109,
  type_manip.py:398 (objects: use default_rotation_mode()). operators/modify_maya.py:694-730 reorder_rotation,
  operators/ik_rp_multi.py:44, operators/graph_curves_203.py:452: Maya order names via table.
- prim_history.py:88-114 SCENE_VIEW/to_scene/from_scene and option_windows_spec.py:79 `_AXES`, operators/scene_axes.py:
  option-window X/Y/Z are "scene axes" (= Channel Box axes); with Y-up they must mean Maya axes (identity to the Y-up
  frame). Same for menu_extras.py:325-349 Planar X/Y/Z, mesh_maya.py:23 Mirror axis, symmetry.py:14-57, snap_align.py
  :131/:319-321 (min/max flip on Maya Z), option_windows_surfaces.py:102-119, option_windows_rig.py:62/175/293/326/341,
  joint_tool.py:514, joints.py:139, option_windows_deform.py:150, option_windows_199.py:35.
- Import / export (done 2026-11-24): FBX and Alembic imports read the file's own Maya channels (rotate order,
  pivots, keys + tangents; operators/file_io_xform.py, file_io_abc.py = a small Ogawa reader), FBX joints get Maya
  joint frames + jointOrient (fbx_rig_import.orient_like_maya); kit FBX export writes the kit's channels, pivots,
  rotate order, real keys, camera / light PostRotation and group Look 0 (operators/fbx_xform_export.py). All Y-up
  only. Limits: one pivot (a separate scale pivot is folded in); Alembic export keeps Blender's matrices (no rotate
  order / pivots); joint curves are still baked per frame on export.
- ui/maya_prefs_data.py:111-112 "Up axis: Y" marked missing: point it at the new preference.
- Cameras / spot / directional / area lights / image planes made by the Create menu (LEVEL rx 90, create.py) carry
  `axis_display.REST_PROP`; `cb_values` get/set subtract that turn (`axis_display.rest_offset / shown_rotation /
  stored_rotation`), so the Channel Box reads Maya's 0. Still inexact: F-curves keep Blender values (Graph Editor +90),
  the cmds shim (camera command, rotate, xform -ro, worldMatrix, constrained values) ignores the turn, startup
  cameras / imports are unflagged. Blender's own C UI (transform header "along global Y", N-panel) stays Z-up.
