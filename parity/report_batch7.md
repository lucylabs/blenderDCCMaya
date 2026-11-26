# Maya parity report

Generated 2026-11-24T19:24:51. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T19:24:43).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 750_ut_linear_mm | PASS | 0 |  | #229 |
| 751_ut_linear_m | PASS | 0 |  | #229 |
| 752_ut_linear_in | PASS | 0 |  | #229 |
| 753_ut_linear_ft | PASS | 0 |  | #229 |
| 754_ut_linear_mm_create | PASS | 0 |  | #229 |
| 755_ut_linear_in_setattr | PASS | 0 |  | #229 |
| 756_ut_angle_rad_query | PASS | 0 |  | #229 |
| 757_ut_angle_rad_set | PASS | 0 |  | #229 |
| 758_ut_time_ntsc_keys | FAIL | 16 |  | #308 |
| 759_ut_time_pal_keys | FAIL | 16 |  | #308 |
| 760_ut_time_game_keys | FAIL | 16 |  | #308 |
| 761_ut_time_ntsc_no_update | FAIL | 14 |  | #308 |
| 762_ut_time_48fps | FAIL | 15 |  | #308 |
| 763_ut_time_ntsc_values | FAIL | 4 |  | #308 |
| 764_ut_playback_by | FAIL | 1 |  |  |
| 765_ut_playback_speed | FAIL | 5 | unsupported | #308 |
| 766_ca_abc_roundtrip_anim | FAIL | 10 | adapter | #123 |
| 767_ca_abc_uvwrite | FAIL | 1 | adapter | #123 |
| 768_ca_abc_no_uvwrite | FAIL | 1 | adapter | #123 |
| 769_ca_abc_worldspace | FAIL | 1 | adapter | #123 |
| 770_ca_abc_no_worldspace | FAIL | 19 | adapter | #123 |
| 771_ca_abc_strip_namespaces | FAIL | 7 | adapter | #123 |
| 772_ca_abc_keep_namespaces | FAIL | 5 | adapter | #123 |
| 773_ca_abc_partial_range | FAIL | 10 | adapter | #123 |
| 774_ca_abc_hierarchy_anim | FAIL | 25 | adapter | #123 |
| 776_au_sound_file | FAIL | 6 | adapter |  |
| 777_au_sound_offset | FAIL | 3 | adapter |  |
| 778_au_sound_name_edit | FAIL | 3 | adapter |  |
| 779_au_sound_setattr | FAIL | 8 | adapter |  |
| 780_au_sound_ntsc | FAIL | 4 | adapter |  |
| 781_au_sound_two_delete | FAIL | 4 | adapter |  |
| 782_rl_lightlink_default | PASS | 0 | adapter | #101, #123 |
| 783_rl_lightlink_break | PASS | 0 | adapter | #101, #123 |
| 784_rl_lightlink_make | FAIL | 1 | adapter | #101, #123 |
| 785_rl_lightlink_two_lights | PASS | 0 | adapter | #101, #123 |
| 786_rl_shadowlink_break | PASS | 0 | adapter | #101, #123 |
| 787_rl_renderlayer_create | FAIL | 4 | unsupported | #101, #123 |
| 788_rl_renderlayer_members | FAIL | 3 | unsupported | #101, #123 |
| 789_rl_renderlayer_current | FAIL | 3 | unsupported | #101, #123 |
| 790_rl_rendersetup_override | FAIL | 4 |  | #101, #123 |
| 791_sl_initialize | FAIL | 2 | adapter | #106, #164 |
| 792_sl_add_layer | FAIL | 2 | adapter | #106, #164 |
| 793_sl_layer_opacity_enabled | FAIL | 1 | adapter | #106, #164 |
| 795_ek_cut_option_curve | FAIL | 5 |  | #467 |
| 796_ek_cut_option_keys_paste | FAIL | 1 |  | #467 |
| 797_ek_paste_replace | PASS | 0 |  | #467 |
| 798_ek_paste_replace_completely | FAIL | 18 |  | #467 |
| 799_ek_paste_merge_offsets | PASS | 0 |  | #467 |
| 800_ek_paste_insert_copies | PASS | 0 |  | #467 |
| 801_ek_delete_keys_range | FAIL | 1 |  | #467 |
| 802_ek_delete_keys_object | FAIL | 15 |  | #467 |
| 803_ek_breakdown_follows_key | FAIL | 4 |  | #496 |
| 804_ek_breakdown_convert | PASS | 0 |  | #496 |
| 805_ek_hold_current_keys | FAIL | 10 |  | #467 |
| 806_ek_mute_channel | FAIL | 1 | adapter | #111 |
| 807_ek_unmute | PASS | 0 | adapter | #111 |
| 808_ek_mute_two_channels | FAIL | 2 | adapter | #111 |
| 809_ek_bake_driven_channel | FAIL | 1 |  | #128, #469 |
| 810_ek_bake_channel_sample2 | PASS | 0 |  | #128, #469 |
| 811_ek_step_key_next_prev | PASS | 0 | adapter | #467 |
| 812_ek_step_key_wrap | FAIL | 4 | adapter | #467 |
| 813_rc_character_options | PASS | 0 |  | #103, #104 |
| 814_rc_character_all_keyable | PASS | 0 |  | #103, #104 |
| 815_rc_character_channels | PASS | 0 |  | #103, #104 |
| 816_rc_character_add_remove | PASS | 0 |  | #103, #104 |
| 817_rc_character_select_members | FAIL | 4 | unsupported | #103, #104 |
| 818_rc_character_key | FAIL | 12 |  | #103, #104 |
| 819_rc_rivet_vertex | FAIL | 4 | adapter | #112, #280 |
| 820_rc_rivet_face | FAIL | 4 | adapter | #112, #280 |
| 821_rc_rivet_follows | FAIL | 3 | adapter | #112, #280 |
| 822_rc_proximity_pin | FAIL | 13 | adapter | #112, #280 |
| 823_rc_closest_point | FAIL | 7 | adapter | #112, #280 |
| 824_rc_remove_target_cmd | PASS | 0 |  | #112, #280 |
| 825_rc_remove_target_menu | PASS | 0 | adapter | #112, #280 |
| 826_rc_remove_last_target | FAIL | 2 | adapter | #112, #280 |

## Details

### 750_ut_linear_mm: PASS

currentUnit -linear mm after a move in cm: getAttr / xform -ws / bbox read back in millimetres (back to cm at the end).

Issues: #229


### 751_ut_linear_m: PASS

currentUnit -linear m after a move in cm: getAttr / xform -ws / bbox read back in metres (back to cm at the end).

Issues: #229


### 752_ut_linear_in: PASS

currentUnit -linear in after a move in cm: getAttr / xform -ws / bbox read back in inches (back to cm at the end).

Issues: #229


### 753_ut_linear_ft: PASS

currentUnit -linear ft after a move in cm: getAttr / xform -ws / bbox read back in feet (back to cm at the end).

Issues: #229


### 754_ut_linear_mm_create: PASS

currentUnit -linear mm, then polyCube -w 20 -h 10 -d 5 and move 10 mm: back in cm the cube is 2 x 1 x 0.5 at x = 1.

Issues: #229


### 755_ut_linear_in_setattr: PASS

currentUnit -linear in, setAttr translateX 2 and move -r 0 1 0 (inches), back to cm: 5.08 / 2.54.

Issues: #229


### 756_ut_angle_rad_query: PASS

currentUnit -angle rad after rotate 45 30 0: getAttr / xform -q -ro read back in radians (scene stays in rad).

Issues: #229


### 757_ut_angle_rad_set: PASS

currentUnit -angle rad, rotate 0.5 0 0 and setAttr rotateY 1.0 (radians), back to deg: 28.648 / 57.296.

Issues: #229


### 758_ut_time_ntsc_keys: FAIL

Keys at 1 / 24 / 48 (film), currentUnit -time ntsc: keys keep their seconds (1.25 / 30 / 60), time 24 -> 30, ranges scaled.

Issues: #308

- query out_keys: Maya (1.25, 30, 60), ours (1, 24, 48)
- query out_range: Maya (1.25, 150, 1.25, 250), ours (1, 150, 1, 250)
- box translateX: Maya 5, ours 6.4993
- box rotate_pivot_wsX: Maya 5, ours 6.4993
- box world position: Maya (5, 0, 0), ours (6.4993, 0, 0)
- boxShape: 8 of 8 vertices differ (max 1.499 cm)
-   vertex 0: Maya (4.5, -0.5, 0.5), ours (5.9993, -0.5, 0.5)
-   vertex 2: Maya (4.5, 0.5, 0.5), ours (5.9993, 0.5, 0.5)
-   vertex 4: Maya (4.5, 0.5, -0.5), ours (5.9993, 0.5, -0.5)
-   vertex 6: Maya (4.5, -0.5, -0.5), ours (5.9993, -0.5, -0.5)
-   vertex 1: Maya (5.5, -0.5, 0.5), ours (6.9993, -0.5, 0.5)
-   vertex 3: Maya (5.5, 0.5, 0.5), ours (6.9993, 0.5, 0.5)
-   vertex 5: Maya (5.5, 0.5, -0.5), ours (6.9993, 0.5, -0.5)
-   vertex 7: Maya (5.5, -0.5, -0.5), ours (6.9993, -0.5, -0.5)
- box.translateX key times: Maya (1.25, 30, 60), ours (1, 24, 48)
- box.translateX in-between values differ on 59 frames (worst frame 49: Maya 8.9111, ours None)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 759_ut_time_pal_keys: FAIL

Keys at 1 / 24 / 48 (film), currentUnit -time pal (25 fps): keys, current time and playback ranges retimed.

Issues: #308

- query out_keys: Maya (1.0417, 25, 50), ours (1, 24, 48)
- query out_range: Maya (1.0417, 125, 1.0417, 208.3333), ours (1, 125, 1, 208)
- box translateX: Maya 5, ours 5.2207
- box rotate_pivot_wsX: Maya 5, ours 5.2207
- box world position: Maya (5, 0, 0), ours (5.2207, 0, 0)
- boxShape: 8 of 8 vertices differ (max 0.2207 cm)
-   vertex 0: Maya (4.5, -0.5, 0.5), ours (4.7207, -0.5, 0.5)
-   vertex 2: Maya (4.5, 0.5, 0.5), ours (4.7207, 0.5, 0.5)
-   vertex 4: Maya (4.5, 0.5, -0.5), ours (4.7207, 0.5, -0.5)
-   vertex 6: Maya (4.5, -0.5, -0.5), ours (4.7207, -0.5, -0.5)
-   vertex 1: Maya (5.5, -0.5, 0.5), ours (5.7207, -0.5, 0.5)
-   vertex 3: Maya (5.5, 0.5, 0.5), ours (5.7207, 0.5, 0.5)
-   vertex 5: Maya (5.5, 0.5, -0.5), ours (5.7207, 0.5, -0.5)
-   vertex 7: Maya (5.5, -0.5, -0.5), ours (5.7207, -0.5, -0.5)
- box.translateX key times: Maya (1.0417, 25, 50), ours (1, 24, 48)
- box.translateX in-between values differ on 49 frames (worst frame 49: Maya 9.9845, ours None)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 760_ut_time_game_keys: FAIL

Keys at 1 / 24 / 48 (film), currentUnit -time game (15 fps): keys 0.625 / 15 / 30.

Issues: #308

- query out_keys: Maya (0.625, 15, 30), ours (1, 24, 48)
- query out_range: Maya (0.625, 75, 0.625, 125), ours (1, 75, 1, 125)
- box translateX: Maya 5, ours 2.5929
- box rotate_pivot_wsX: Maya 5, ours 2.5929
- box world position: Maya (5, 0, 0), ours (2.5929, 0, 0)
- boxShape: 8 of 8 vertices differ (max 2.407 cm)
-   vertex 1: Maya (5.5, -0.5, 0.5), ours (3.0929, -0.5, 0.5)
-   vertex 3: Maya (5.5, 0.5, 0.5), ours (3.0929, 0.5, 0.5)
-   vertex 5: Maya (5.5, 0.5, -0.5), ours (3.0929, 0.5, -0.5)
-   vertex 7: Maya (5.5, -0.5, -0.5), ours (3.0929, -0.5, -0.5)
-   vertex 0: Maya (4.5, -0.5, 0.5), ours (2.0929, -0.5, 0.5)
-   vertex 2: Maya (4.5, 0.5, 0.5), ours (2.0929, 0.5, 0.5)
-   vertex 4: Maya (4.5, 0.5, -0.5), ours (2.0929, 0.5, -0.5)
-   vertex 6: Maya (4.5, -0.5, -0.5), ours (2.0929, -0.5, -0.5)
- box.translateX key times: Maya (0.625, 15, 30), ours (1, 24, 48)
- box.translateX in-between values differ on 31 frames (worst frame 0: Maya 0, ours None)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 761_ut_time_ntsc_no_update: FAIL

currentUnit -time ntsc -updateAnimation false: key frame numbers stay 1 / 24 / 48.

Issues: #308

- query out_range: Maya (1.25, 150, 1.25, 250), ours (1, 150, 1, 250)
- box translateX: Maya 6.3557, ours 6.4993
- box rotate_pivot_wsX: Maya 6.3557, ours 6.4993
- box world position: Maya (6.3557, 0, 0), ours (6.4993, 0, 0)
- boxShape: 8 of 8 vertices differ (max 0.1436 cm)
-   vertex 0: Maya (5.8557, -0.5, 0.5), ours (5.9993, -0.5, 0.5)
-   vertex 2: Maya (5.8557, 0.5, 0.5), ours (5.9993, 0.5, 0.5)
-   vertex 4: Maya (5.8557, 0.5, -0.5), ours (5.9993, 0.5, -0.5)
-   vertex 6: Maya (5.8557, -0.5, -0.5), ours (5.9993, -0.5, -0.5)
-   vertex 1: Maya (6.8557, -0.5, 0.5), ours (6.9993, -0.5, 0.5)
-   vertex 3: Maya (6.8557, 0.5, 0.5), ours (6.9993, 0.5, 0.5)
-   vertex 5: Maya (6.8557, 0.5, -0.5), ours (6.9993, 0.5, -0.5)
-   vertex 7: Maya (6.8557, -0.5, -0.5), ours (6.9993, -0.5, -0.5)
- box.translateX in-between values differ on 45 frames (worst frame 32: Maya 6.9015, ours 7.0528)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 762_ut_time_48fps: FAIL

currentUnit -time 48fps: Maya names it 'show'; keys 2 / 48 / 96.

Issues: #308

- query out_keys: Maya (2, 48, 96), ours (1, 24, 48)
- box translateX: Maya 5, ours 10
- box rotate_pivot_wsX: Maya 5, ours 10
- box world position: Maya (5, 0, 0), ours (10, 0, 0)
- boxShape: 8 of 8 vertices differ (max 5 cm)
-   vertex 0: Maya (4.5, -0.5, 0.5), ours (9.5, -0.5, 0.5)
-   vertex 2: Maya (4.5, 0.5, 0.5), ours (9.5, 0.5, 0.5)
-   vertex 4: Maya (4.5, 0.5, -0.5), ours (9.5, 0.5, -0.5)
-   vertex 6: Maya (4.5, -0.5, -0.5), ours (9.5, -0.5, -0.5)
-   vertex 1: Maya (5.5, -0.5, 0.5), ours (10.5, -0.5, 0.5)
-   vertex 3: Maya (5.5, 0.5, 0.5), ours (10.5, 0.5, 0.5)
-   vertex 5: Maya (5.5, 0.5, -0.5), ours (10.5, 0.5, -0.5)
-   vertex 7: Maya (5.5, -0.5, -0.5), ours (10.5, -0.5, -0.5)
- box.translateX key times: Maya (2, 48, 96), ours (1, 24, 48)
- box.translateX in-between values differ on 95 frames (worst frame 49: Maya 5.1084, ours None)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 763_ut_time_ntsc_values: FAIL

After currentUnit -time ntsc the curve is the same in seconds: getAttr -time 15 / 30 / 45 = film 12 / 24 / 36.

Issues: #308

- query out_ntsc: Maya (1.7531, 5, 8.1383), ours (2.5929, 6.4993, 9.855)
- box.translateX key times: Maya (1.25, 30, 60), ours (1, 24, 48)
- box.translateX in-between values differ on 59 frames (worst frame 49: Maya 8.9111, ours None)
- current time: Maya 1.25, ours 1.0

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 764_ut_playback_by: FAIL

playbackOptions -by 2, then -by 0.5: Playback By queried back.

- query out_by05: Maya 0.5, ours 1

### 765_ut_playback_speed: FAIL

playbackOptions -playbackSpeed 0.5 -maxPlaybackSpeed 1, then -fps 25: speeds and fps queried back.

Issues: #308

- unsupported: playbackOptions: Invalid flag 'playbackSpeed'
- query out_fps: Maya 0, ours not reached
- query out_mps: Maya 1, ours not reached
- query out_ps: Maya 0.5, ours not reached
- query out_unit: Maya 'film', ours not reached

### 766_ca_abc_roundtrip_anim: FAIL

AbcExport -frameRange 1 10 -root |box of a keyed cube, delete it, AbcImport: names and world position / rotation at frames 1, 5, 10.

Issues: #123

- animation box.translateX only in ours
- animation box.translateZ only in ours
- animation box.translateY only in ours
- animation box.rotateX only in ours
- animation box.rotateZ only in ours
- animation box.rotateY only in ours
- animation box.scaleX only in ours
- animation box.scaleZ only in ours
- animation box.scaleY only in ours
- selection: Maya [], ours ['box']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 767_ca_abc_uvwrite: FAIL

AbcExport -uvWrite of a 2 x 2 plane, delete, AbcImport: mesh, UVs and polyEvaluate -uv come back.

Issues: #123

- selection: Maya [], ours ['plate']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 768_ca_abc_no_uvwrite: FAIL

AbcExport without -uvWrite, delete, AbcImport: the plane comes back with no UVs (polyEvaluate -uv 0).

Issues: #123

- selection: Maya [], ours ['plate']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 769_ca_abc_worldspace: FAIL

AbcExport -worldSpace -root |grp|box (group moved 5 and rotated 90): imported box is a root at its world position.

Issues: #123

- selection: Maya [], ours ['box']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 770_ca_abc_no_worldspace: FAIL

AbcExport -root |grp|box without -worldSpace: imported box keeps only its local transform (0 2 0).

Issues: #123

- query out_parent: Maya None, ours ('grp')
- query out_roots: Maya ('box'), ours ('grp')
- query out_ws: Maya (0, 2, 0), ours (5, 2, -0)
- transforms only in ours: grp
- box parent: Maya None, ours 'grp'
- box translateY: Maya 2, ours 0
- box rotate_pivot_wsX: Maya 0, ours 5
- box world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (3.139e-07, 7.55e-08, -1, 0, -7.55e-08, 1, 7.55e-08, 0, 1, 7.55e-08, 3.139e-07)
- box world position: Maya (0, 2, 0), ours (5, 2, 1.51e-07)
- boxShape: 8 of 8 vertices differ (max 6 cm)
-   vertex 2: Maya (-0.5, 2.5, 0.5), ours (5.5, 2.5, 0.5)
-   vertex 0: Maya (-0.5, 1.5, 0.5), ours (5.5, 1.5, 0.5)
-   vertex 4: Maya (-0.5, 2.5, -0.5), ours (4.5, 2.5, 0.5)
-   vertex 6: Maya (-0.5, 1.5, -0.5), ours (4.5, 1.5, 0.5)
-   vertex 1: Maya (0.5, 1.5, 0.5), ours (5.5, 1.5, -0.5)
-   vertex 3: Maya (0.5, 2.5, 0.5), ours (5.5, 2.5, -0.5)
-   vertex 5: Maya (0.5, 2.5, -0.5), ours (4.5, 2.5, -0.5)
-   vertex 7: Maya (0.5, 1.5, -0.5), ours (4.5, 1.5, -0.5)
- selection: Maya [], ours ['grp', 'box']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 771_ca_abc_strip_namespaces: FAIL

AbcExport -stripNamespaces of chr:box, delete, AbcImport: comes back as box.

Issues: #123

- unsupported: Invalid flag 'stripNamespaces'
- query out_roots: Maya ('box'), ours not reached
- query out_ws: Maya (1, 0, 0), ours not reached
- transforms missing in ours: box
- transforms only in ours: chr:box
- Maya's mesh boxShape (box) is chr:boxShape (chr:box) in ours
- selection: Maya [], ours ['chr:box']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace

### 772_ca_abc_keep_namespaces: FAIL

AbcExport of chr:box without -stripNamespaces, delete, AbcImport: the imported name.

Issues: #123

- query out_roots: Maya ('chr:box'), ours ('chr_box')
- transforms missing in ours: chr:box
- transforms only in ours: chr_box
- Maya's mesh chr:boxShape (chr:box) is chr_boxShape (chr_box) in ours
- selection: Maya [], ours ['chr_box']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 773_ca_abc_partial_range: FAIL

AbcExport -frameRange 3 6 of a cube keyed 1 -> 10: imported cache holds before 3 and after 6 (frames 1, 3, 6, 8).

Issues: #123

- animation box.translateX only in ours
- animation box.translateZ only in ours
- animation box.translateY only in ours
- animation box.rotateX only in ours
- animation box.rotateZ only in ours
- animation box.rotateY only in ours
- animation box.scaleX only in ours
- animation box.scaleZ only in ours
- animation box.scaleY only in ours
- selection: Maya [], ours ['box']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 774_ca_abc_hierarchy_anim: FAIL

AbcExport -worldSpace -uvWrite of a group rotating over 1-10 with a child cube, delete, AbcImport: hierarchy and child world positions at 1, 5, 10.

Issues: #123

- query out_children: Maya ('box'), ours None
- query out_roots: Maya ('grp'), ours ('box', 'grp')
- box parent: Maya 'grp', ours None
- box rotateY: Maya 0, ours 90
- grp translateX: Maya 0, ours 3
- grp world position: Maya (3, 0, 3), ours (3, 0, 0)
- animation box.translateX only in ours
- animation box.translateZ only in ours
- animation box.translateY only in ours
- animation box.rotateX only in ours
- animation box.rotateZ only in ours
- animation box.rotateY only in ours
- animation box.scaleX only in ours
- animation box.scaleZ only in ours
- animation box.scaleY only in ours
- animation grp.translateX only in ours
- animation grp.translateZ only in ours
- animation grp.translateY only in ours
- animation grp.rotateX only in ours
- animation grp.rotateZ only in ours
- animation grp.rotateY only in ours
- animation grp.scaleX only in ours
- animation grp.scaleZ only in ours
- animation grp.scaleY only in ours
- selection: Maya [], ours ['box', 'grp']

- note: loadPlugin is not in the kit's cmds shim: run through the harness stand-in no-op (the kit's translators are built in)
- note: AbcExport is not in the kit's cmds shim: run through the harness stand-in the kit's Alembic writer with the Maya preset (file_io.write, as Cache > Alembic Cache > Export Selection) + Blender's Alembic options for -frameRange / -uvWrite / -worldSpace
- note: AbcImport is not in the kit's cmds shim: run through the harness stand-in allset.file_import (File > Import, Best Guess, Maya Units and Axes)

### 776_au_sound_file: FAIL

Audio > Import Audio: sound -file on a 2 s mono .wav: node type, file, offset, length (48 frames at film), end time.

- error in ours: RuntimeError: No object matches name: b7_tone_2s.wav
- query out_end: Maya 48, ours 49
- query out_file: Maya 'b7_tone_2s.wav', ours not reached
- query out_name: Maya 'b7_tone_2s', ours 'b7_tone_2s.wav'
- query out_offset: Maya 0, ours 1
- query out_type: Maya 'audio', ours not reached

- note: sound is not in the kit's cmds shim: run through the harness stand-in allset.import_audio (Audio > Import Audio: a sound strip); -offset / -sourceStart / -sourceEnd move / trim the strip

### 777_au_sound_offset: FAIL

sound -file -offset 10: the clip starts at frame 10, end time 58.

- error in ours: RuntimeError: No object matches name: b7_tone_2s.wav
- query out_file: Maya 'b7_tone_2s.wav', ours not reached
- query out_type: Maya 'audio', ours not reached

- note: sound is not in the kit's cmds shim: run through the harness stand-in allset.import_audio (Audio > Import Audio: a sound strip); -offset / -sourceStart / -sourceEnd move / trim the strip

### 778_au_sound_name_edit: FAIL

sound -name dialog, then sound -e -offset 5 -sourceStart 12 -sourceEnd 36: the trimmed clip's queries.

- error in ours: RuntimeError: No object matches name: dialog
- query out_file: Maya 'b7_tone_2s.wav', ours not reached
- query out_type: Maya 'audio', ours not reached

- note: sound is not in the kit's cmds shim: run through the harness stand-in allset.import_audio (Audio > Import Audio: a sound strip); -offset / -sourceStart / -sourceEnd move / trim the strip

### 779_au_sound_setattr: FAIL

setAttr on the audio node (offset 20, sourceStart 6, sourceEnd 30): sound -q reads the attributes back.

- error in ours: ValueError: No object matches name: b7_tone_2s
- query out_attrs: Maya (20, 6, 30), ours not reached
- query out_end: Maya 44, ours not reached
- query out_file: Maya 'b7_tone_2s.wav', ours not reached
- query out_length: Maya 48, ours not reached
- query out_offset: Maya 20, ours not reached
- query out_src: Maya (6, 30), ours not reached
- query out_type: Maya 'audio', ours not reached

- note: sound is not in the kit's cmds shim: run through the harness stand-in allset.import_audio (Audio > Import Audio: a sound strip); -offset / -sourceStart / -sourceEnd move / trim the strip

### 780_au_sound_ntsc: FAIL

currentUnit -time ntsc, then sound -file: the 2 s clip is 60 frames long.

- error in ours: RuntimeError: No object matches name: b7_tone_2s.wav
- query out_file: Maya 'b7_tone_2s.wav', ours not reached
- query out_type: Maya 'audio', ours not reached
- current time: Maya 1.25, ours 1.0

- note: sound is not in the kit's cmds shim: run through the harness stand-in allset.import_audio (Audio > Import Audio: a sound strip); -offset / -sourceStart / -sourceEnd move / trim the strip

### 781_au_sound_two_delete: FAIL

Two sounds (2 s and 1 s files), delete the first: ls -type audio lists the rest.

- error in ours: ValueError: No object matches name: first
- query out_after: Maya ('second'), ours not reached
- query out_before: Maya ('first', 'second'), ours ()
- query out_len: Maya 24, ours not reached

- note: sound is not in the kit's cmds shim: run through the harness stand-in allset.import_audio (Audio > Import Audio: a sound strip); -offset / -sourceStart / -sourceEnd move / trim the strip

### 782_rl_lightlink_default: PASS

Light linking: a new point light lights every object (lightlink -q -light, transforms only).

Issues: #101, #123


- note: lightlink is not in the kit's cmds shim: run through the harness stand-in object.light_linking_receivers_link / blockers_link (Lighting/Shading > Make / Break Light / Shadow Links); queries read Blender's light linking

### 783_rl_lightlink_break: PASS

Lighting/Shading > Break Light Links (lightlink -b) on boxA: the light lights ballB only, boxA has no light.

Issues: #101, #123


- note: lightlink is not in the kit's cmds shim: run through the harness stand-in object.light_linking_receivers_link / blockers_link (Lighting/Shading > Make / Break Light / Shadow Links); queries read Blender's light linking

### 784_rl_lightlink_make: FAIL

Break then Make Light Links (lightlink -make) on boxA: both lit again.

Issues: #101, #123

- query out_lit: Maya ('ballB', 'boxA'), ours ('boxA')

- note: lightlink is not in the kit's cmds shim: run through the harness stand-in object.light_linking_receivers_link / blockers_link (Lighting/Shading > Make / Break Light / Shadow Links); queries read Blender's light linking

### 785_rl_lightlink_two_lights: PASS

Two lights, break key -> boxA only: boxA lit by fill only, ballB by both.

Issues: #101, #123


- note: lightlink is not in the kit's cmds shim: run through the harness stand-in object.light_linking_receivers_link / blockers_link (Lighting/Shading > Make / Break Light / Shadow Links); queries read Blender's light linking

### 786_rl_shadowlink_break: PASS

Break Shadow Links (lightlink -b -shadow) on ballB: shadow query lists boxA only; light links unchanged.

Issues: #101, #123


- note: lightlink is not in the kit's cmds shim: run through the harness stand-in object.light_linking_receivers_link / blockers_link (Lighting/Shading > Make / Break Light / Shadow Links); queries read Blender's light linking

### 787_rl_renderlayer_create: FAIL

Legacy render layer: createRenderLayer boxA -name bg -noRecurse: layers and members.

Issues: #101, #123

- unsupported: createRenderLayer
- query out_layer: Maya 'bg', ours not reached
- query out_layers: Maya ('bg', 'defaultRenderLayer'), ours not reached
- query out_members: Maya ('boxA'), ours not reached

### 788_rl_renderlayer_members: FAIL

editRenderLayerMembers: add ballB, remove boxA from layer bg; members queried after each.

Issues: #101, #123

- unsupported: createRenderLayer
- query out_added: Maya ('ballB', 'boxA'), ours not reached
- query out_removed: Maya ('ballB'), ours not reached

### 789_rl_renderlayer_current: FAIL

editRenderLayerGlobals -currentRenderLayer bg and back: current layer queried.

Issues: #101, #123

- unsupported: createRenderLayer
- query out_back: Maya 'defaultRenderLayer', ours not reached
- query out_current: Maya 'defaultRenderLayer', ours not reached

### 790_rl_rendersetup_override: FAIL

Render Setup (Python API): layer 'beauty', collection 'balls' (pattern ball*), visibility override 0 on it, switch to the layer: members and visibility.

Issues: #101, #123

- error in ours: ModuleNotFoundError: No module named 'maya.app'
- query out_members: Maya ('|ballB'), ours not reached
- query out_vis: Maya (False, True), ours not reached
- query out_vis_default: Maya True, ours not reached

### 791_sl_initialize: FAIL

Skin > Initialize Skin Layers on a 3-joint skinned cylinder: one base layer holding the skin's weights; skin weights unchanged.

Issues: #106, #164

- query out_data: Maya ('ngSkinToolsData_skin'), ours ()
- query out_layers: Maya (('Base weights', True, 1, 0)), ours (('Base Weights', True, 1, 0))

- note: mel:InitializeSkinLayers is not in the kit's cmds shim: run through the harness stand-in allset.skin_layers_init (Skin > Initialize Skin Layers)
- note: ngst2Layers is not in the kit's cmds shim: run through the harness stand-in the kit's skin layer stack (Skin Tools window: allset.skin_layer_add, layer opacity / enabled)

### 792_sl_add_layer: FAIL

Skin layers: add an empty layer L2 on top (ngst2Layers -addLayer): layer list, current layer, its weights empty, skin unchanged.

Issues: #106, #164

- query out_current: Maya 1, ours 2
- query out_layers: Maya (('Base weights', True, 1, 0), ('L2', True, 1, 1)), ours (('Base Weights', True, 1, 0), ('L2', True, 1, 1))

- note: mel:InitializeSkinLayers is not in the kit's cmds shim: run through the harness stand-in allset.skin_layers_init (Skin > Initialize Skin Layers)
- note: ngst2Layers is not in the kit's cmds shim: run through the harness stand-in the kit's skin layer stack (Skin Tools window: allset.skin_layer_add, layer opacity / enabled)

### 793_sl_layer_opacity_enabled: FAIL

Skin layers: base layer opacity 0.5, second layer disabled: listLayers reads them back; skin weights unchanged.

Issues: #106, #164

- query out_layers: Maya (('Base weights', True, 0.5, 0), ('L2', False, 1, 1)), ours (('Base Weights', True, 0.5, 0), ('L2', False, 1, 1))

- note: mel:InitializeSkinLayers is not in the kit's cmds shim: run through the harness stand-in allset.skin_layers_init (Skin > Initialize Skin Layers)
- note: ngst2Layers is not in the kit's cmds shim: run through the harness stand-in the kit's skin layer stack (Skin Tools window: allset.skin_layer_add, layer opacity / enabled)

### 795_ek_cut_option_curve: FAIL

Edit > Keys > Cut Keys, time 3:12, option curve: keys 5 and 10 go, keys at 3 and 12 keep the curve's shape there.

Issues: #467

- query out_times: Maya (1, 3, 12, 15, 20), ours (1, 15, 20)
- query out_values: Maya (0, 1.1667, 5.232, 3, 0), ours (0, 3, 0)
- box.translateX key times: Maya (1, 3, 12, 15, 20), ours (1, 15, 20)
- box.translateX key values: Maya (0, 1.1667, 5.232, 3, 0), ours (0, 3, 0)
- box.translateX in-between values differ on 17 frames (worst frame 9: Maya 5.7129, ours 1.8192)

- note: box.translateX tangents: Maya fixed/fixed, ours auto_clamped/auto_clamped

### 796_ek_cut_option_keys_paste: FAIL

Cut Keys 5:10 (option keys) then Paste Keys at 30 on the same channel: the clipboard lands at 30.

Issues: #467

- box.translateX in-between values differ on 4 frames (worst frame 32: Maya 4.536, ours 4.344)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 797_ek_paste_replace: PASS

Copy Keys 1:10, Paste Keys over 5:15 with option replace (dst keys in 5:15 replaced by the clipboard).

Issues: #467


- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 798_ek_paste_replace_completely: FAIL

Copy Keys 1:10, Paste Keys with option replaceCompletely: dst curve = the clipboard.

Issues: #467

- error in ours: RuntimeError: Error: Keyframe not in F-Curve
- query out_times: Maya (1, 5, 10), ours not reached
- query out_values: Maya (0, 4, 2), ours not reached
- dst translateY: Maya 0, ours 7
- dst rotate_pivot_wsY: Maya 0, ours 7
- dst world position: Maya (0, 0, 0), ours (0, 7, 5.285e-07)
- dstShape: 8 of 8 vertices differ (max 7 cm)
-   vertex 6: Maya (-0.5, -0.5, -0.5), ours (-0.5, 6.5, -0.5)
-   vertex 7: Maya (0.5, -0.5, -0.5), ours (0.5, 6.5, -0.5)
-   vertex 0: Maya (-0.5, -0.5, 0.5), ours (-0.5, 6.5, 0.5)
-   vertex 1: Maya (0.5, -0.5, 0.5), ours (0.5, 6.5, 0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.5), ours (-0.5, 7.5, -0.5)
-   vertex 5: Maya (0.5, 0.5, -0.5), ours (0.5, 7.5, -0.5)
-   vertex 2: Maya (-0.5, 0.5, 0.5), ours (-0.5, 7.5, 0.5)
-   vertex 3: Maya (0.5, 0.5, 0.5), ours (0.5, 7.5, 0.5)
- dst.translateY key times: Maya (1, 5, 10), ours (8)
- dst.translateY key values: Maya (0, 4, 2), ours (7)
- dst.translateY in-between values differ on 10 frames (worst frame 1: Maya 0, ours None)

- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 799_ek_paste_merge_offsets: PASS

Copy Keys 1:10, Paste Keys option merge with timeOffset 20 and valueOffset 10.

Issues: #467


- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 800_ek_paste_insert_copies: PASS

Copy Keys 1:10, Paste Keys at 12 option insert, copies 2: two copies and later keys pushed.

Issues: #467


- note: dst.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: src.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 801_ek_delete_keys_range: FAIL

Edit > Keys > Delete Keys over 3:12 (cutKey -clear): keys 5 and 10 removed, clipboard untouched.

Issues: #467

- box.translateX in-between values differ on 4 frames (worst frame 42: Maya 1.512, ours 1.944)

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 802_ek_delete_keys_object: FAIL

Delete Keys on the object (cutKey -clear, no attribute): every channel's keys gone; values stay at the current time.

Issues: #467

- query out_values: Maya (0, 0), ours (4.1701, 18.7654)
- box translateX: Maya 0, ours 4.1701
- box rotateZ: Maya 0, ours 18.7654
- box rotate_pivot_wsX: Maya 0, ours 4.1701
- box world matrix axes: Maya (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1), ours (0.9468, 0.3217, 2.429e-08, 0, -0.3217, 0.9468, -4.013e-09, 0, -2.429e-08, -4.013e-09, 1)
- box world position: Maya (0, 0, 0), ours (4.1701, 0, 0)
- boxShape: 8 of 8 vertices differ (max 4.36 cm)
-   vertex 0: Maya (-0.5, -0.5, 0.5), ours (3.8575, -0.6343, 0.5)
-   vertex 6: Maya (-0.5, -0.5, -0.5), ours (3.8575, -0.6343, -0.5)
-   vertex 7: Maya (0.5, -0.5, -0.5), ours (4.8044, -0.3126, -0.5)
-   vertex 1: Maya (0.5, -0.5, 0.5), ours (4.8044, -0.3126, 0.5)
-   vertex 2: Maya (-0.5, 0.5, 0.5), ours (3.5358, 0.3126, 0.5)
-   vertex 4: Maya (-0.5, 0.5, -0.5), ours (3.5358, 0.3126, -0.5)
-   vertex 5: Maya (0.5, 0.5, -0.5), ours (4.4827, 0.6343, -0.5)
-   vertex 3: Maya (0.5, 0.5, 0.5), ours (4.4827, 0.6343, 0.5)

### 803_ek_breakdown_follows_key: FAIL

Key > Set Breakdown at 11 between keys 1 and 21; move key 21 -> 41: the breakdown keeps its relative time (21).

Issues: #496

- query out_breakdown: Maya (21), ours (11)
- query out_times: Maya (1, 21, 41), ours (1, 11, 41)
- box.translateY key times: Maya (1, 21, 41), ours (1, 11, 41)
- box.translateY in-between values differ on 39 frames (worst frame 10: Maya 2.8451, ours 7.614)

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 804_ek_breakdown_convert: PASS

keyframe -e -breakdown true on a normal key and false on the breakdown: breakdown list swaps.

Issues: #496


- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 805_ek_hold_current_keys: FAIL

Key > Hold Current Keys (setKeyframe -insert on the selection) at 5: a key on the animated channel only, curve unchanged.

Issues: #467

- query out_curves: Maya ('box_translateX'), ours ('box_rotateX', 'box_rotateY', 'box_rotateZ', 'box_scaleX', 'box_scaleY', 'box_scaleZ', 'box_translateX', 'box_translateY', 'box_translateZ', 'box_visibility')
- animation box.translateY only in ours
- animation box.translateZ only in ours
- animation box.rotateX only in ours
- animation box.rotateY only in ours
- animation box.rotateZ only in ours
- animation box.scaleX only in ours
- animation box.scaleY only in ours
- animation box.scaleZ only in ours
- animation box.hide_viewport[0] only in ours

- note: box.translateX tangents: Maya fixed/fixed, ours free/free

### 806_ek_mute_channel: FAIL

Mute translateX at frame 4 (mute box.tx): the channel holds 3 at other frames; rotateY still animates.

Issues: #111

- animation box.translateX only in ours

- note: mute is not in the kit's cmds shim: run through the harness stand-in Channel Box > Mute Selected (allset.cb_mute: F-curve mute)
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 807_ek_unmute: PASS

Mute translateX then Unmute (mute -disable -force): the channel animates again.

Issues: #111


- note: mute is not in the kit's cmds shim: run through the harness stand-in Channel Box > Mute Selected (allset.cb_mute: F-curve mute)
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 808_ek_mute_two_channels: FAIL

Mute translateX and rotateY at frame 4: both hold; mute -q lists them.

Issues: #111

- animation box.translateX only in ours
- animation box.rotateY only in ours

- note: mute is not in the kit's cmds shim: run through the harness stand-in Channel Box > Mute Selected (allset.cb_mute: F-curve mute)

### 809_ek_bake_driven_channel: FAIL

Key > Bake Channel (bakeResults box.ty -t 1:5) of a driven key channel driven by a keyed locator: time keys 1-5.

Issues: #128, #469

- query out_driver: Maya ('box_translateY'), ours None

- note: box.translateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: drv.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 810_ek_bake_channel_sample2: PASS

bakeResults on one channel of a constrained cube, -sampleBy 2 over 1:9, constraint kept.

Issues: #128, #469


- note: box.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: drv.translateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 811_ek_step_key_next_prev: PASS

Playback > Next / Previous Key (findKeyframe -which next / previous from frame 7) and first / last.

Issues: #467


- note: findKeyframe is not in the kit's cmds shim: run through the harness stand-in allset.key_jump (Playback > Next / Previous Key); first / last from the keys
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 812_ek_step_key_wrap: FAIL

findKeyframe -which next from the last key wraps to the first; -which previous from the first wraps to the last.

Issues: #467

- unsupported: Invalid flag 'attribute'
- query out_next_attr: Maya 10, ours not reached
- query out_next_last: Maya 20, ours 1
- query out_prev_first: Maya 1, ours 20

- note: findKeyframe is not in the kit's cmds shim: run through the harness stand-in allset.key_jump (Playback > Next / Previous Key); first / last from the keys
- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 813_rc_character_options: PASS

Control > Create Character Set (option box defaults: exclude visibility and scale): members.

Issues: #103, #104


### 814_rc_character_all_keyable: PASS

character -name hero on a cube with no excludes: every keyable channel (translate, rotate, scale, visibility).

Issues: #103, #104


### 815_rc_character_channels: PASS

character box.tx box.ry -name hero: a character set from two channels.

Issues: #103, #104


### 816_rc_character_add_remove: PASS

Add to Character Set (a sphere's translate) and Remove from Character Set (box.tx).

Issues: #103, #104


### 817_rc_character_select_members: FAIL

Control > Select Character Set Members: select the objects of the set's members.

Issues: #103, #104

- unsupported: character: Invalid flag 'nodesOnly'
- query out_nodes: Maya ('ball', 'ball', 'ball', 'ball', 'ball', 'ball', 'box', 'box', 'box', 'box', 'box', 'box'), ours not reached
- query out_sel: Maya ('ball', 'box'), ours not reached
- selection: Maya ['ball', 'box'], ours []

### 818_rc_character_key: FAIL

setKeyframe on the character set at 1 and 10 (box moved): every member channel keyed.

Issues: #103, #104

- box translateX: Maya 5, ours 0
- box rotate_pivot_wsX: Maya 5, ours 0
- box world position: Maya (5, 0, 0), ours (0, 0, 0)
- boxShape: 8 of 8 vertices differ (max 5 cm)
-   vertex 1: Maya (5.5, -0.5, 0.5), ours (0.5, -0.5, 0.5)
-   vertex 3: Maya (5.5, 0.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 5: Maya (5.5, 0.5, -0.5), ours (0.5, 0.5, -0.5)
-   vertex 7: Maya (5.5, -0.5, -0.5), ours (0.5, -0.5, -0.5)
-   vertex 0: Maya (4.5, -0.5, 0.5), ours (-0.5, -0.5, 0.5)
-   vertex 2: Maya (4.5, 0.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 4: Maya (4.5, 0.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 6: Maya (4.5, -0.5, -0.5), ours (-0.5, -0.5, -0.5)

### 819_rc_rivet_vertex: FAIL

Constrain > Rivet on a plane vertex (2027 uvPin): a locator at the vertex.

Issues: #112, #280

- pinOutput parent: Maya None, ours 'plate'
- pinOutput translateX: Maya 0, ours 1; translateY: Maya 0, ours 2
- pinOutput world matrix axes: Maya (0, 1, 2.22e-16, 0, 0, -2.22e-16, 1, 0, 1, 0, 0), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- selection: Maya ['uvPin1', 'pinOutput'], ours ['pinOutput']

- note: mel:Rivet is not in the kit's cmds shim: run through the harness stand-in spaceLocator + object.vertex_parent_set (Constrain > Rivet = Vertex Parent)

### 820_rc_rivet_face: FAIL

Constrain > Rivet on a plane face: a locator at the face centre.

Issues: #112, #280

- pinOutput parent: Maya None, ours 'plate'
- pinOutput translateX: Maya 0, ours 1; translateZ: Maya 0, ours -1
- pinOutput world matrix axes: Maya (0, 1, 2.22e-16, 0, 0, -2.22e-16, 1, 0, 1, 0, 0), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- selection: Maya ['uvPin1', 'pinOutput'], ours ['pinOutput']

- note: mel:Rivet is not in the kit's cmds shim: run through the harness stand-in spaceLocator + object.vertex_parent_set (Constrain > Rivet = Vertex Parent)

### 821_rc_rivet_follows: FAIL

Rivet on a vertex, then move that vertex up 1 and the plane 3 in x: the locator follows.

Issues: #112, #280

- pinOutput parent: Maya None, ours 'plate'
- pinOutput world matrix axes: Maya (0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- selection: Maya ['uvPin1', 'pinOutput'], ours ['pinOutput']

- note: mel:Rivet is not in the kit's cmds shim: run through the harness stand-in spaceLocator + object.vertex_parent_set (Constrain > Rivet = Vertex Parent)

### 822_rc_proximity_pin: FAIL

Constrain > Proximity Pin (plane then locator selected), then move the plane: pinned locator's world position.

Issues: #112, #280

- query out_locs: Maya ('pinInput', 'pinMe'), ours ('pinMe')
- query out_pos: Maya ((0.5, 2.25, 0.5), (0.5, 2.25, 0.5)), ours ((0.5, 2.25, 0.5))
- transforms only in ours: proximityPin1Output0
- pinInput parent: Maya 'plate', ours None
- pinInput shape: Maya 'pinInputShape', ours None
- pinInput shape_type: Maya 'locator', ours None
- pinInput rotate_pivot_wsY: Maya 2.25, ours 0.25
- pinInput world position: Maya (0.5, 2.25, 0.5), ours (0.5, 0.25, 0.5)
- pinInputShape.localPosition: Maya (0, 0, 0), ours None
- pinInputShape.localScale: Maya (1, 1, 1), ours None
- pinMe translateX: Maya 0, ours 0.5; translateY: Maya 0, ours 2.25; translateZ: Maya 0, ours 0.5
- constraints (owner, type): Maya [], ours [('pinMe', 'parentConstraint')]
- selection: Maya ['proximityPin1', 'pinInput'], ours ['plate', 'pinMe', 'pinInput']

- note: mel:ProximityPin is not in the kit's cmds shim: run through the harness stand-in allset.proximity_pin (Constrain > Proximity Pin, default options)
- note: constraint names: Maya [], ours ['proximityPin1']

### 823_rc_closest_point: FAIL

Constrain > Closest Point (sphere then locator selected): the point on the sphere nearest (3, 0.5, 0.4).

Issues: #112, #280

- query out_locs: Maya ('cpConstraintIn', 'cpConstraintPos', 'probe'), ours ('probe')
- transforms missing in ours: cpConstraintIn, cpConstraintPos
- probe translateX: Maya 3, ours 0.9808; translateY: Maya 0.5, ours 0.1951; translateZ: Maya 0.4, ours 1.473e-08
- probe rotate_pivot_wsX: Maya 3, ours 0.9808; rotate_pivot_wsY: Maya 0.5, ours 0.1951; rotate_pivot_wsZ: Maya 0.4, ours -0
- probe world position: Maya (3, 0.5, 0.4), ours (0.9808, 0.1951, 1.473e-08)
- constraints (owner, type): Maya [], ours [('probe', 'SHRINKWRAP')]
- selection: Maya ['cpConstraintPos'], ours ['ball', 'probe']

- note: mel:ClosestPointOn is not in the kit's cmds shim: run through the harness stand-in allset.constrain SHRINKWRAP (Constrain > Closest Point)
- note: constraint names: Maya [], ours ['Shrinkwrap']

### 824_rc_remove_target_cmd: PASS

pointConstraint with two targets, then -remove tgtB: one target, box at tgtA.

Issues: #112, #280


### 825_rc_remove_target_menu: PASS

Constrain > Remove Target (tgtB and box selected) on a parentConstraint with two targets.

Issues: #112, #280


- note: mel:RemoveConstraintTarget is not in the kit's cmds shim: run through the harness stand-in allset.remove_constraint_target (Constrain > Remove Target)

### 826_rc_remove_last_target: FAIL

Remove Target on an orientConstraint's only target: the constraint node remains with no targets.

Issues: #112, #280

- query out_exists: Maya False, ours True
- query out_targets: Maya None, ours ()

- note: mel:RemoveConstraintTarget is not in the kit's cmds shim: run through the harness stand-in allset.remove_constraint_target (Constrain > Remove Target)
