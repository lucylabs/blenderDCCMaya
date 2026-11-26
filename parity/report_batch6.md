# Maya parity report

Generated 2026-11-24T17:44:15. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-24T17:35:27).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 620_nc_rebuild_default | FAIL | 9 | adapter | #114 |
| 621_nc_rebuild_linear8 | FAIL | 11 | adapter | #114 |
| 622_nc_rebuild_kr2 | FAIL | 9 | adapter | #114 |
| 623_nc_rebuild_keep_cps | FAIL | 6 | adapter | #114 |
| 624_nc_reverse | FAIL | 1 | adapter | #114 |
| 625_nc_offset_circle | FAIL | 7 | adapter | #114 |
| 626_nc_offset_open | FAIL | 6 | adapter | #114 |
| 627_nc_fillet | FAIL | 6 | adapter | #114 |
| 628_nc_attach | FAIL | 9 | adapter | #114 |
| 629_nc_attach_blend | FAIL | 9 | adapter | #114 |
| 630_nc_detach | FAIL | 11 | adapter | #114 |
| 631_nc_detach_two | FAIL | 7 | adapter | #114 |
| 632_nc_extend | FAIL | 6 | unsupported | #114 |
| 633_nc_extend_circular_start | FAIL | 5 | unsupported | #114 |
| 634_nc_insert_knot | FAIL | 5 | unsupported | #114 |
| 635_nc_insert_knot_between | FAIL | 5 | unsupported | #114 |
| 636_nc_smooth | FAIL | 7 | adapter | #114 |
| 637_nc_close | FAIL | 6 | adapter | #114 |
| 638_nc_close_blend | FAIL | 1 | adapter | #114 |
| 639_nc_open_circle | FAIL | 5 | adapter | #114 |
| 640_nc_curve_on_surface | FAIL | 7 | unsupported | #114 |
| 641_nc_bezier | FAIL | 5 | unsupported | #114 |
| 642_nc_bezier_two_segments | FAIL | 3 | unsupported | #114 |
| 643_nc_arclen | PASS | 0 | adapter | #114 |
| 644_nc_point_on_curve | FAIL | 3 | adapter | #114 |
| 645_nc_point_on_curve_percent | PASS | 0 | adapter | #114 |
| 646_nc_point_on_curve_node | FAIL | 3 | adapter | #114 |
| 650_ns_loft_two | FAIL | 6 | adapter | #114, #138 |
| 651_ns_loft_three | FAIL | 9 | adapter | #114, #138 |
| 652_ns_loft_ss2_linear | FAIL | 9 | adapter | #114, #138 |
| 653_ns_loft_nonuniform | FAIL | 10 | adapter | #114, #138 |
| 654_ns_revolve_default | FAIL | 4 | adapter | #114, #138 |
| 655_ns_revolve_half | FAIL | 4 | adapter | #114, #138 |
| 656_ns_revolve_x_axis | FAIL | 2 | adapter | #114, #138 |
| 657_ns_revolve_linear | FAIL | 5 | adapter | #114, #138 |
| 658_ns_extrude_tube | FAIL | 2 | adapter | #114, #138 |
| 659_ns_extrude_distance | FAIL | 4 | adapter | #114, #138 |
| 660_ns_planar | FAIL | 7 | adapter | #114, #138 |
| 661_ns_birail1 | FAIL | 2 | adapter | #114, #138 |
| 662_ns_birail2 | FAIL | 5 | unsupported | #114, #138 |
| 663_ns_boundary | FAIL | 3 | adapter | #114, #138 |
| 664_ns_square | FAIL | 2 | adapter | #114, #138 |
| 665_ns_rebuild_surface | FAIL | 4 | adapter | #114, #138 |
| 666_ns_rebuild_surface_linear | FAIL | 5 |  | #114, #138 |
| 667_ns_reverse_u | FAIL | 2 | adapter | #114, #138 |
| 668_ns_reverse_swap | FAIL | 2 | adapter | #114, #138 |
| 669_ns_insert_isoparm | FAIL | 4 | unsupported | #114, #138 |
| 670_ns_point_on_surface | FAIL | 6 | unsupported | #114, #138 |
| 671_ns_point_on_surface_param | FAIL | 3 | unsupported | #114, #138 |
| 672_nt_n2p_general | FAIL | 6 |  | #114 |
| 673_nt_n2p_count_tris | FAIL | 6 |  | #114 |
| 674_nt_n2p_standard_chord | FAIL | 6 |  | #114 |
| 675_nt_n2p_general_uniform | FAIL | 4 |  | #114 |
| 680_xm_spin_edge | FAIL | 6 | adapter | #321 |
| 681_xm_spin_edge_back | FAIL | 6 | adapter | #321 |
| 682_xm_move_vertex_t | FAIL | 3 | adapter | #321 |
| 683_xm_move_vertex_local | PASS | 0 | adapter | #321 |
| 684_xm_move_edge_local | PASS | 0 | adapter | #321 |
| 685_xm_move_facet_local | PASS | 0 | adapter | #321 |
| 686_xm_move_facet_scale | PASS | 0 | adapter | #321 |
| 687_xm_move_facet_world_scale | FAIL | 5 | adapter | #321 |
| 688_xm_slide_edge | FAIL | 5 | adapter | #262, #391 |
| 689_xm_slide_edge_abs | FAIL | 6 | adapter | #262, #391 |
| 690_xm_extrude_kft_off_div | PASS | 0 |  | #184, #418 |
| 691_xm_extrude_kft_on_div | PASS | 0 |  | #184, #418 |
| 692_xm_bevel_mitering_uniform | FAIL | 3 |  | #149, #213 |
| 693_xm_bevel_mitering_patch | FAIL | 3 |  | #149, #213 |
| 694_xm_bevel_chamfer_off | FAIL | 3 |  | #368 |
| 695_xm_bevel_chamfer_off_3seg | FAIL | 3 |  | #368 |
| 696_xm_cut | FAIL | 7 | unsupported |  |
| 697_xm_cut_delete | FAIL | 11 | unsupported |  |
| 698_xm_project_curve | FAIL | 5 | unsupported |  |
| 699_xm_duplicate_edge | FAIL | 3 | adapter | #321 |
| 700_xm_duplicate_edge_quarter | FAIL | 3 | adapter | #321 |
| 701_xm_merge_edge | FAIL | 5 | unsupported |  |
| 702_xm_merge_edge_first | FAIL | 5 | unsupported |  |
| 703_xm_bridge_blend_taper | FAIL | 3 |  | #337 |
| 704_xm_bridge_linear_div | FAIL | 3 |  | #337 |
| 705_xm_bridge_smooth_path | FAIL | 12 |  | #337 |
| 706_xm_fill_hole_both_caps | FAIL | 1 |  | #337, #463 |
| 707_xm_fill_hole_one_edge | FAIL | 1 |  | #337, #463 |
| 708_xm_fill_hole_plane_object | FAIL | 1 |  | #337, #463 |
| 709_xm_fill_hole_inner_edges | FAIL | 5 | unsupported | #337, #463 |
| 710_xs_constraint_angle_edges | FAIL | 3 | unsupported | #435 |
| 711_xs_constraint_orient | FAIL | 3 | unsupported | #435 |
| 712_xs_constraint_border_edges | FAIL | 3 | unsupported |  |
| 713_xs_constraint_border_verts | FAIL | 3 | unsupported |  |
| 714_xs_constraint_area | FAIL | 3 | unsupported |  |
| 715_xs_constraint_order | FAIL | 3 | unsupported |  |
| 716_xs_constraint_sides | FAIL | 3 | unsupported |  |
| 717_xs_hard_edges | FAIL | 3 | unsupported |  |
| 718_xs_mesh_border_mel | FAIL | 3 | unsupported | #463 |
| 719_xs_constraint_length | FAIL | 3 | unsupported |  |
| 720_xs_uvset_create | FAIL | 2 | adapter |  |
| 721_xs_uvset_rename | PASS | 0 | adapter |  |
| 722_xs_uvset_copy | FAIL | 1 | adapter |  |
| 723_xs_uvset_delete | FAIL | 1 | adapter |  |
| 724_xs_uvset_current | FAIL | 2 | adapter |  |
| 730_xo_freeze_normals | FAIL | 1 | adapter |  |
| 731_xo_freeze_normals_n2 | PASS | 0 | adapter |  |
| 732_xo_lock_normals | FAIL | 3 | adapter | #342 |
| 733_xo_unlock_normals | FAIL | 2 | adapter | #342 |
| 734_xo_set_normal_xyz | PASS | 0 | adapter | #342 |
| 735_xo_transfer_positions_component | FAIL | 7 | adapter |  |
| 736_xo_transfer_positions_world | FAIL | 13 | adapter |  |
| 737_xo_transfer_uvs | FAIL | 2 | adapter |  |
| 738_xo_poly_transfer_vertices | FAIL | 7 | unsupported |  |
| 739_xo_poly_transfer_uvs | FAIL | 8 | unsupported |  |
| 740_xo_smooth_exponential_c05 | FAIL | 6 |  |  |
| 741_xo_smooth_linear | FAIL | 3 |  |  |
| 742_xo_smooth_linear_dv2 | FAIL | 5 |  |  |
| 743_xo_smooth_exp_keep_border_off | PASS | 0 |  |  |
| 744_xo_smooth_exp_keep_border_on | PASS | 0 |  |  |
| 745_xo_reduce_30 | FAIL | 4 |  |  |
| 746_xo_reduce_30_triangulate_off | FAIL | 5 |  |  |

## Details

### 620_nc_rebuild_default: FAIL

Curves > Rebuild (rebuildCurve -rt 0 -s 4 -d 3 -kr 0, menu defaults) of a 5-CV cubic curve.

Issues: #114

- error in ours: ValueError: No attribute 'minMaxValue' on crv
- query out_range: Maya (0, 1), ours not reached
- curveShape1: 5 of 7 CVs differ (max 0.06935 cm)
-   cv 1: Maya (0.2401, 0.3602, 0), ours (0.2786, 0.4179, 3.155e-08)
-   cv 2: Maya (1.7413, 2.5758, 0), ours (1.7158, 2.5247, 1.906e-07)
-   cv 3: Maya (3.7104, 0.272, 0), ours (3.7209, 0.2945, 2.224e-08)
-   cv 5: Maya (7.4419, 0.5581, 0), ours (7.448, 0.552, 4.168e-08)
-   cv 4: Maya (6.0458, 1.4332, 0), ours (6.043, 1.4337, 1.082e-07)
- selection: Maya [], ours ['crv']

- note: rebuildCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_rebuild (Curves > Rebuild)

### 621_nc_rebuild_linear8: FAIL

rebuildCurve -s 8 -d 1 (linear, 8 spans) with keepRange 1 (keep original parameter range).

Issues: #114

- error in ours: ValueError: No attribute 'minMaxValue' on crv
- query out_range: Maya (0, 2), ours not reached
- curveShape1: 7 of 9 CVs differ (max 0.08827 cm)
-   cv 7: Maya (7.1836, 0.8164, 0), ours (7.121, 0.7542, 5.694e-08)
-   cv 1: Maya (0.6372, 0.9559, 0), ours (0.6857, 0.9273, 7.001e-08)
-   cv 6: Maya (5.9926, 1.1049, 0), ours (6.0082, 1.115, 8.418e-08)
-   cv 2: Maya (1.6491, 1.6346, 0), ours (1.6376, 1.6354, 1.235e-07)
-   cv 5: Maya (4.8769, 0.8087, 0), ours (4.8727, 0.8097, 6.113e-08)
-   cv 3: Maya (2.7763, 1.503, 0), ours (2.7782, 1.5007, 1.133e-07)
-   cv 4: Maya (3.7459, 0.7746, 0), ours (3.7464, 0.7752, 5.853e-08)
- selection: Maya [], ours ['crv']

- note: rebuildCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_rebuild (Curves > Rebuild)

### 622_nc_rebuild_kr2: FAIL

rebuildCurve -s 3 -d 3 -kr 2 (parameter range 0 to #spans).

Issues: #114

- error in ours: ValueError: No attribute 'minMaxValue' on crv
- query out_range: Maya (0, 3), ours not reached
- query out_spans: Maya 3, ours not reached
- curveShape1: 4 of 6 CVs differ (max 0.117 cm)
-   cv 1: Maya (0.8356, 1.2534, 0), ours (0.7707, 1.1561, 8.728e-08)
-   cv 4: Maya (6.8772, 1.1228, 0), ours (6.9438, 1.0562, 7.974e-08)
-   cv 3: Maya (5.5554, 0.3752, 0), ours (5.5416, 0.4366, 3.297e-08)
-   cv 2: Maya (2.0276, 1.77, 0), ours (2.0456, 1.8031, 1.361e-07)
- selection: Maya [], ours ['crv']

- note: rebuildCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_rebuild (Curves > Rebuild)

### 623_nc_rebuild_keep_cps: FAIL

rebuildCurve -kcp 1 -d 2 (keep control points: one span per CV, degree 2).

Issues: #114

- unsupported: Invalid flag 'kcp'
- query out_deg: Maya 2, ours not reached
- query out_spans: Maya 3, ours not reached
- curveShape1 degree: Maya (2), ours (3)
- curveShape1 spans: Maya (3), ours (2)
- selection: Maya [], ours ['crv']

- note: rebuildCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_rebuild (Curves > Rebuild)

### 624_nc_reverse: FAIL

Curves > Reverse Direction (reverseCurve) of a 5-CV curve: the CV order flips.

Issues: #114

- selection: Maya [], ours ['crv']

- note: reverseCurve is not in the kit's cmds shim: run through the harness stand-in curve.switch_direction (Curves > Reverse Direction)
- note: pointOnCurve is not in the kit's cmds shim: run through the harness stand-in kit NURBS evaluation (operators/curves_math_eval)

### 625_nc_offset_circle: FAIL

Curves > Offset > Offset Curve (offsetCurve -d 1) of a radius-3 circle (Y normal): Maya offsets it inward, a closed cubic of 15 spans.

Issues: #114

- query out_len: Maya 13.1599, ours 12.5524
- query out_nodes: Maya ('offsetNurbsCurve1', 'offsetCurve1'), ours ('offsetNurbsCurve1')
- offsetNurbsCurve1 rotateOrder: Maya 'xyz', ours 'xzy'
- offsetNurbsCurveShape1 degree: Maya (3), ours (1)
- offsetNurbsCurveShape1 spans: Maya (15), ours (96)
- offsetNurbsCurveShape1 form: Maya ('closed'), ours ('periodic')
- offsetNurbsCurveShape1 cv_counts: Maya (18), ours (96)

- note: offsetCurve is not in the kit's cmds shim: run through the harness stand-in allset.offset_curve (Curves > Offset > Offset Curve)
- note: arclen is not in the kit's cmds shim: run through the harness stand-in kit NURBS evaluation (operators/curves_math_eval)

### 626_nc_offset_open: FAIL

offsetCurve -d 0.5 of an open planar CV curve in the XY plane (normal Z).

Issues: #114

- query out_nodes: Maya ('offsetNurbsCurve1', 'offsetCurve1'), ours ('offsetNurbsCurve1')
- query out_spans: Maya 8, ours 31
- offsetNurbsCurve1 rotateOrder: Maya 'xyz', ours 'xzy'
- offsetNurbsCurveShape1 degree: Maya (3), ours (1)
- offsetNurbsCurveShape1 spans: Maya (8), ours (31)
- offsetNurbsCurveShape1 cv_counts: Maya (11), ours (32)

- note: offsetCurve is not in the kit's cmds shim: run through the harness stand-in allset.offset_curve (Curves > Offset > Offset Curve)

### 627_nc_fillet: FAIL

Curves > Fillet (filletCurve -r 1) between two crossing straight lines: a circular arc curve.

Issues: #114

- filletedCurve1 rotateOrder: Maya 'xyz', ours 'xzy'
- filletedCurveShape1: 4 of 4 CVs differ (max 2 cm)
-   cv 3: Maya (0, 1, 0), ours (0, -1, -7.55e-08)
-   cv 0: Maya (1, 0, 0), ours (-1, 0, 0)
-   cv 2: Maya (0, 0.4142, 0), ours (1.301e-16, -0.4142, -3.127e-08)
-   cv 1: Maya (0.4142, 0, 0), ours (-0.4142, 1.301e-16, 9.82e-24)

- note: filletCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_fillet (Curves > Fillet)

### 628_nc_attach: FAIL

Curves > Attach (attachCurve, menu defaults: connect, keep multiple knots) of two end-to-end lines/curves.

Issues: #114

- error in ours: ValueError: No object matches name: cA
- query out_nodes: Maya ('cA', 'cB', 'attachCurve1'), ours ('cAattachedCurve1')
- query out_spans: Maya 4, ours not reached
- transforms missing in ours: cA, cB
- transforms only in ours: cAattachedCurve1
- NURBS curveShape1 (cA) missing in ours
- NURBS curveShape2 (cB) missing in ours
- NURBS shapes only in ours: cAattachedCurveShape1
- selection: Maya ['cB'], ours ['cAattachedCurve1']

- note: attachCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_attach (Curves > Attach)

### 629_nc_attach_blend: FAIL

attachCurve -m 1 -bb 0.5 (blend) of two curves with a gap between them.

Issues: #114

- error in ours: ValueError: No object matches name: cA
- query out_nodes: Maya ('cA', 'cB'), ours ('cAattachedCurve1')
- query out_spans: Maya 2, ours not reached
- transforms missing in ours: cA, cB
- transforms only in ours: cAattachedCurve1
- NURBS curveShape1 (cA) missing in ours
- NURBS curveShape2 (cB) missing in ours
- NURBS shapes only in ours: cAattachedCurveShape1
- selection: Maya [], ours ['cAattachedCurve1']

- note: attachCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_attach (Curves > Attach)

### 630_nc_detach: FAIL

Curves > Detach (detachCurve at u=0.75 of a 2-span curve): two curves.

Issues: #114

- query out_curves: Maya ('crvdetachedCurve2', 'crv'), ours ('crvdetachedCurve1', 'crv')
- query out_nodes: Maya ('crvdetachedCurve2', 'crv'), ours ('crvdetachedCurve1', 'crv')
- transforms missing in ours: crvdetachedCurve2
- transforms only in ours: crvdetachedCurve1
- curveShape1: 3 of 4 CVs differ (max 0.9014 cm)
-   cv 1: Maya (1.5, 2.25, 0), ours (2, 3, 2.265e-07)
-   cv 2: Maya (2.4375, 1.6875, 0), ours (3, 1, 7.55e-08)
-   cv 3: Maya (3.2344, 1.1602, 0), ours (4, 0.75, 5.662e-08)
- NURBS crvdetachedCurveShape2 (crvdetachedCurve2) missing in ours
- NURBS shapes only in ours: crvdetachedCurveShape1
- selection: Maya ['crvdetachedCurve2'], ours ['crv']

- note: detachCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_detach (Curves > Detach, at the nearest CV)

### 631_nc_detach_two: FAIL

detachCurve at two parameters (u=0.5 and u=1.5): three pieces.

Issues: #114

- query out_nodes: Maya ('crvdetachedCurve2', 'crvdetachedCurve3', 'crv'), ours ('crv')
- transforms missing in ours: crvdetachedCurve2, crvdetachedCurve3
- curveShape1 spans: Maya (1), ours (2)
- curveShape1 cv_counts: Maya (4), ours (5)
- NURBS crvdetachedCurveShape2 (crvdetachedCurve2) missing in ours
- NURBS crvdetachedCurveShape3 (crvdetachedCurve3) missing in ours
- selection: Maya ['crvdetachedCurve2', 'crvdetachedCurve3'], ours ['crv']

- note: detachCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_detach (Curves > Detach, at the nearest CV)

### 632_nc_extend: FAIL

Curves > Extend > Extend Curve (extendCurve -d 2, menu defaults: linear, end at end) of a CV curve.

Issues: #114

- unsupported: extendCurve
- query out_len: Maya 11.2827, ours not reached
- query out_nodes: Maya ('crv'), ours not reached
- curveShape1 spans: Maya (5), ours (2)
- curveShape1 cv_counts: Maya (8), ours (5)
- selection: Maya [], ours ['crv']

### 633_nc_extend_circular_start: FAIL

extendCurve -et 1 (circular) -s 0 (start) -d 1.

Issues: #114

- unsupported: extendCurve
- query out_spans: Maya 5, ours not reached
- curveShape1 spans: Maya (5), ours (2)
- curveShape1 cv_counts: Maya (8), ours (5)
- selection: Maya [], ours ['crv']

### 634_nc_insert_knot: FAIL

Curves > Insert Knot (insertKnotCurve -p 0.5 -nk 1) on a 2-span curve: shape kept, one more span.

Issues: #114

- unsupported: insertKnotCurve
- query out_spans: Maya 3, ours not reached
- curveShape1 spans: Maya (3), ours (2)
- curveShape1 cv_counts: Maya (6), ours (5)
- selection: Maya [], ours ['crv']

### 635_nc_insert_knot_between: FAIL

insertKnotCurve between two params (-ib 1 -nk 2): two knots evenly between u=0 and u=1.

Issues: #114

- unsupported: insertKnotCurve
- query out_spans: Maya 4, ours not reached
- curveShape1 spans: Maya (4), ours (2)
- curveShape1 cv_counts: Maya (7), ours (5)
- selection: Maya [], ours ['crv']

### 636_nc_smooth: FAIL

Curves > Smooth (smoothCurve -s 10) on all CVs of a zig-zag 7-CV curve, ends kept.

Issues: #114

- curveShape1: 5 of 7 CVs differ (max 2.811 cm)
-   cv 2: Maya (2.2394, 2.8627, 0), ours (2, 0.0615, 4.646e-09)
-   cv 4: Maya (3.7606, 2.8627, 0), ours (4, 0.0615, 4.646e-09)
-   cv 3: Maya (3, 2.2986, 0), ours (3, 0.071, 5.363e-09)
-   cv 5: Maya (5, 2, 0), ours (5, 0.0356, 2.685e-09)
-   cv 1: Maya (1, 2, 0), ours (1, 0.0356, 2.685e-09)
- selection: Maya [], ours ['zig']

- note: smoothCurve is not in the kit's cmds shim: run through the harness stand-in allset.curve_smooth_curves (Curves > Smooth)

### 637_nc_close: FAIL

Curves > Open/Close (closeCurve -ps 1, menu: preserve shape) of an open 5-CV curve: periodic.

Issues: #114

- curveShape1: 4 of 5 CVs differ (max 0.5645 cm)
-   cv 0: Maya (-0.305, -0.475, 0), ours (0, 0, 0)
-   cv 4: Maya (8.305, -0.3175, 0), ours (8, 0, 0)
-   cv 1: Maya (1.95, 3.1, 0), ours (2, 3, 2.265e-07)
-   cv 3: Maya (6.05, 2.075, 0), ours (6, 2, 1.51e-07)
- selection: Maya [], ours ['crv']

- note: closeCurve is not in the kit's cmds shim: run through the harness stand-in curve.cyclic_toggle (Curves > Open/Close)

### 638_nc_close_blend: FAIL

closeCurve -ps 0 (ignore shape: move ends together) of an open curve.

Issues: #114

- selection: Maya [], ours ['crv']

- note: closeCurve is not in the kit's cmds shim: run through the harness stand-in curve.cyclic_toggle (Curves > Open/Close)

### 639_nc_open_circle: FAIL

Open/Close on a periodic circle (closeCurve opens it): form open, CVs kept.

Issues: #114

- ringShape: 4 of 8 CVs differ (max 1.626 cm)
-   cv 7: Maya (1.4142, -8.66e-17, 1.4142), ours (2.2164, -4.098e-23, 5.429e-16)
-   cv 0: Maya (-5.551e-17, 1.225e-16, -2), ours (1.5672, 1.183e-07, -1.5672)
-   cv 1: Maya (-0.5224, 1.225e-16, -2), ours (1.357e-16, 1.673e-07, -2.2164)
-   cv 6: Maya (1.0448, -1.092e-16, 1.7836), ours (1.5672, -1.183e-07, 1.5672)

- note: closeCurve is not in the kit's cmds shim: run through the harness stand-in curve.cyclic_toggle (Curves > Open/Close)

### 640_nc_curve_on_surface: FAIL

curveOnSurface (degree 3, 4 UV points) on a default NURBS plane: CV count, arc length.

Issues: #114

- unsupported: curveOnSurface
- query out_cos: Maya 'pl->curve1', ours not reached
- query out_count: Maya 1, ours not reached
- query out_len: Maya 11.5621, ours not reached
- transforms missing in ours: curve1
- NURBS curveShape1 (curve1) missing in ours
- selection: Maya ['curve1'], ours ['pl']

### 641_nc_bezier: FAIL

Bezier curve (curve -bezier, one segment) then bezierCurveToNurbs: shape type and CVs.

Issues: #114

- unsupported: bezierCurveToNurbs
- query out_spans: Maya 1, ours not reached
- query out_type: Maya 'bezierCurve', ours 'nurbsCurve'
- query out_type2: Maya 'nurbsCurve', ours not reached
- bez shape: Maya 'bezierShape1', ours 'curveShape1'

- note: Maya names the NURBS shape bezierShape1, ours curveShape1

### 642_nc_bezier_two_segments: FAIL

Bezier curve with two segments (7 points) converted with bezierCurveToNurbs: midpoint position.

Issues: #114

- unsupported: bezierCurveToNurbs
- query out_mid: Maya (3, 0, 0), ours not reached
- bez shape: Maya 'bezierShape1', ours 'curveShape1'

- note: Maya names the NURBS shape bezierShape1, ours curveShape1

### 643_nc_arclen: PASS

arclen of a CV curve, a radius-2 circle and a 10-unit line.

Issues: #114


- note: arclen is not in the kit's cmds shim: run through the harness stand-in kit NURBS evaluation (operators/curves_math_eval)

### 644_nc_point_on_curve: FAIL

pointOnCurve -pr 0.5 queries: position, normalized tangent, tangent, normal, curvature.

Issues: #114

- unsupported: Invalid flag 'nn'
- query out_k: Maya 1.4668, ours not reached
- query out_nn: Maya (-0.2425, -0.9701, 0), ours not reached

- note: pointOnCurve is not in the kit's cmds shim: run through the harness stand-in kit NURBS evaluation (operators/curves_math_eval)

### 645_nc_point_on_curve_percent: PASS

pointOnCurve -top 1 (turnOnPercentage) at 25 / 50 / 100 percent of a curve.

Issues: #114


- note: pointOnCurve is not in the kit's cmds shim: run through the harness stand-in kit NURBS evaluation (operators/curves_math_eval)

### 646_nc_point_on_curve_node: FAIL

pointOnCurve -ch 1 creates a pointOnCurveInfo node: its position attribute at u=1.2.

Issues: #114

- unsupported: Invalid flag 'constructionHistory'
- query out_pos: Maya (4.608, 0.768, 0), ours not reached
- query out_type: Maya 'pointOnCurveInfo', ours not reached

- note: pointOnCurve is not in the kit's cmds shim: run through the harness stand-in kit NURBS evaluation (operators/curves_math_eval)

### 650_ns_loft_two: FAIL

Surfaces > Loft (loft, menu defaults) of two circles: radius 2 at y 0, radius 1 at y 4.

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on loftedSurface1
- query out_nodes: Maya ('loftedSurface1', 'loft1'), ours ('loftedSurface1')
- query out_spans: Maya (8, 1), ours not reached
- c0 shape: Maya 'c0Shape', ours 'cShape0'
- c1 shape: Maya 'c1Shape', ours 'cShape1'
- loftedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: loft is not in the kit's cmds shim: run through the harness stand-in allset.loft (Surfaces > Loft)
- note: Maya names the NURBS shape c0Shape, ours cShape0
- note: Maya names the NURBS shape c1Shape, ours cShape1

### 651_ns_loft_three: FAIL

loft of three circles (-u 1 -ss 1 -d 3): spans and degree.

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on loftedSurface1
- query out_deg: Maya (3, 3), ours not reached
- query out_nodes: Maya ('loftedSurface1', 'loft1'), ours ('loftedSurface1')
- query out_spans: Maya (2, 8), ours not reached
- c0 shape: Maya 'c0Shape', ours 'cShape0'
- c1 shape: Maya 'c1Shape', ours 'cShape1'
- c2 shape: Maya 'c2Shape', ours 'cShape2'
- loftedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'
- loftedSurfaceShape1: U and V swapped (Maya U = our V; compared transposed)

- note: loft is not in the kit's cmds shim: run through the harness stand-in allset.loft (Surfaces > Loft)
- note: Maya names the NURBS shape c0Shape, ours cShape0
- note: Maya names the NURBS shape c1Shape, ours cShape1
- note: Maya names the NURBS shape c2Shape, ours cShape2

### 652_ns_loft_ss2_linear: FAIL

loft of three circles -d 1 -ss 2 (linear, two sections per span).

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on loftedSurface1
- query out_deg: Maya (1, 3), ours not reached
- query out_nodes: Maya ('loftedSurface1', 'loft1'), ours ('loftedSurface1')
- query out_spans: Maya (4, 8), ours not reached
- c0 shape: Maya 'c0Shape', ours 'cShape0'
- c1 shape: Maya 'c1Shape', ours 'cShape1'
- c2 shape: Maya 'c2Shape', ours 'cShape2'
- loftedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'
- loftedSurfaceShape1: U and V swapped (Maya U = our V; compared transposed)

- note: loft is not in the kit's cmds shim: run through the harness stand-in allset.loft (Surfaces > Loft)
- note: Maya names the NURBS shape c0Shape, ours cShape0
- note: Maya names the NURBS shape c1Shape, ours cShape1
- note: Maya names the NURBS shape c2Shape, ours cShape2

### 653_ns_loft_nonuniform: FAIL

loft of three circles -u 0 (chord-length parameterization, not uniform) -d 3.

Issues: #114, #138

- error in ours: ValueError: No attribute 'minMaxRangeV' on loftedSurface1
- query out_nodes: Maya ('loftedSurface1', 'loft1'), ours ('loftedSurface1')
- query out_range: Maya (0, 8), ours not reached
- c0 shape: Maya 'c0Shape', ours 'cShape0'
- c1 shape: Maya 'c1Shape', ours 'cShape1'
- c2 shape: Maya 'c2Shape', ours 'cShape2'
- loftedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'
- loftedSurfaceShape1 spans: Maya (2, 8), ours (8, 4)
- loftedSurfaceShape1 form: Maya ('open', 'periodic'), ours ('periodic', 'open')
- loftedSurfaceShape1 cv_counts: Maya (5, 8), ours (8, 7)

- note: loft is not in the kit's cmds shim: run through the harness stand-in allset.loft (Surfaces > Loft)
- note: Maya names the NURBS shape c0Shape, ours cShape0
- note: Maya names the NURBS shape c1Shape, ours cShape1
- note: Maya names the NURBS shape c2Shape, ours cShape2

### 654_ns_revolve_default: FAIL

Surfaces > Revolve (revolve, menu defaults: Y axis, 0-360, 8 segments) of a profile curve.

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on revolvedSurface1
- query out_nodes: Maya ('revolvedSurface1', 'revolve1'), ours ('revolvedSurface1')
- query out_spans: Maya (2, 8), ours not reached
- revolvedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: revolve is not in the kit's cmds shim: run through the harness stand-in allset.revolve (Surfaces > Revolve)

### 655_ns_revolve_half: FAIL

revolve -ssw 0 -esw 180 -s 4 (half revolution, 4 segments).

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on revolvedSurface1
- query out_nodes: Maya ('revolvedSurface1', 'revolve1'), ours ('revolvedSurface1')
- query out_spans: Maya (2, 4), ours not reached
- revolvedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: revolve is not in the kit's cmds shim: run through the harness stand-in allset.revolve (Surfaces > Revolve)

### 656_ns_revolve_x_axis: FAIL

revolve -ax 1 0 0 (about X) of a profile curve, 6 segments.

Issues: #114, #138

- query out_nodes: Maya ('revolvedSurface1', 'revolve1'), ours ('revolvedSurface1')
- revolvedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: revolve is not in the kit's cmds shim: run through the harness stand-in allset.revolve (Surfaces > Revolve)

### 657_ns_revolve_linear: FAIL

revolve -d 1 -s 6 (linear sweep: a faceted surface).

Issues: #114, #138

- error in ours: ValueError: No attribute 'degreeUV' on revolvedSurface1
- query out_deg: Maya (3, 1), ours not reached
- query out_nodes: Maya ('revolvedSurface1', 'revolve1'), ours ('revolvedSurface1')
- revolvedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'
- revolvedSurfaceShape1 form: Maya ('open', 'closed'), ours ('open', 'open')

- note: revolve is not in the kit's cmds shim: run through the harness stand-in allset.revolve (Surfaces > Revolve)

### 658_ns_extrude_tube: FAIL

Surfaces > Extrude (extrude, Tube, at path, component pivot) of a circle along a curved path.

Issues: #114, #138

- query out_nodes: Maya ('extrudedSurface1', 'extrude1'), ours ('extrudedSurface1')
- extrudedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: extrude is not in the kit's cmds shim: run through the harness stand-in allset.surface_extrude (Surfaces > Extrude)

### 659_ns_extrude_distance: FAIL

extrude -et 0 (distance) -l 5 along Z of a CV curve.

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on extrudedSurface1
- query out_nodes: Maya ('extrudedSurface1', 'extrude1'), ours ('extrudedSurface1')
- query out_spans: Maya (1, 1), ours not reached
- extrudedSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: extrude is not in the kit's cmds shim: run through the harness stand-in allset.surface_extrude (Surfaces > Extrude)

### 660_ns_planar: FAIL

Surfaces > Planar (planarSrf) of a closed linear square curve: a trimmed planar surface.

Issues: #114, #138

- error in ours: RuntimeError: allset.surface_planar: {'CANCELLED'}
- query out_nodes: Maya ('planarTrimmedSurface1', 'planarTrimSurface1'), ours not reached
- query out_type: Maya 'nurbsSurface', ours not reached
- transforms missing in ours: planarTrimmedSurface1
- NURBS planarTrimmedSurfaceShape1 (planarTrimmedSurface1) missing in ours
- curveShape1 form: Maya ('open'), ours ('closed')
- selection: Maya ['planarTrimmedSurface1'], ours ['sq']

- note: planarSrf is not in the kit's cmds shim: run through the harness stand-in allset.surface_planar (Surfaces > Planar)

### 661_ns_birail1: FAIL

Surfaces > Birail > Birail 1 (singleProfileBirailSurface): one profile between two straight rails.

Issues: #114, #138

- query out_nodes: Maya ('singleProfileBirailSurface1', 'spBirailSrf1'), ours ('singleProfileBirailSurface1')
- singleProfileBirailSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: singleProfileBirailSurface is not in the kit's cmds shim: run through the harness stand-in allset.birail1 (Surfaces > Birail > Birail 1)

### 662_ns_birail2: FAIL

Birail 2 (doubleProfileBirailSurface): two profiles (arc and flat) at the rail ends.

Issues: #114, #138

- unsupported: doubleProfileBirailSurface
- query out_nodes: Maya ('dpsBirailSurface1', 'dpBirailSrf1'), ours not reached
- transforms missing in ours: dpsBirailSurface1
- NURBS dpsBirailSurfaceShape1 (dpsBirailSurface1) missing in ours
- selection: Maya ['dpsBirailSurface1'], ours ['prof2']

### 663_ns_boundary: FAIL

Surfaces > Boundary (boundary, menu defaults) of four curves meeting at corners.

Issues: #114, #138

- query out_nodes: Maya ('boundarySurface1', 'boundary1'), ours ('boundarySurface1')
- boundarySurface1 rotateOrder: Maya 'xyz', ours 'xzy'
- boundarySurfaceShape1: same CVs, different CV order (4 of 8)

- note: boundary is not in the kit's cmds shim: run through the harness stand-in allset.surface_boundary (Surfaces > Boundary)

### 664_ns_square: FAIL

Surfaces > Square (squareSurface) of the same four corner-meeting curves.

Issues: #114, #138

- query out_nodes: Maya ('squareSurface1', 'squareSrf1'), ours ('squareSurface1')
- squareSurface1 rotateOrder: Maya 'xyz', ours 'xzy'

- note: squareSurface is not in the kit's cmds shim: run through the harness stand-in allset.surface_boundary (Surfaces > Square)

### 665_ns_rebuild_surface: FAIL

Surfaces > Rebuild (rebuildSurface -su 4 -sv 4 -du 3 -dv 3, menu defaults) of a NURBS sphere.

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on ball
- query out_spans: Maya (4, 4), ours not reached
- ballShape form: Maya ('open', 'periodic'), ours ('open', 'open')
- ballShape cv_counts: Maya (7, 4), ours (7, 7)

- note: rebuildSurface is not in the kit's cmds shim: run through the harness stand-in allset.surface_rebuild (Surfaces > Rebuild)

### 666_ns_rebuild_surface_linear: FAIL

rebuildSurface -du 1 -dv 1 -su 6 -sv 3 of a NURBS plane bent by moving CVs.

Issues: #114, #138

- error in ours: RuntimeError: Components are not supported: pl.cv[1][1]
- query out_spans: Maya (6, 3), ours not reached
- plShape degree: Maya (1, 1), ours (3, 3)
- plShape spans: Maya (6, 3), ours (3, 3)
- plShape cv_counts: Maya (7, 4), ours (6, 6)

### 667_ns_reverse_u: FAIL

Surfaces > Reverse Direction (reverseSurface -d 0, U) of a 3 x 2-span NURBS plane (CV order flips in U).

Issues: #114, #138

- error in ours: ValueError: No attribute 'minMaxRangeU' on pl
- query out_range: Maya (0, 1), ours not reached

- note: reverseSurface is not in the kit's cmds shim: run through the harness stand-in allset.surface_reverse (Surfaces > Reverse Direction)

### 668_ns_reverse_swap: FAIL

reverseSurface -d 3 (swap U and V) of a NURBS plane with 3 x 1 spans.

Issues: #114, #138

- error in ours: ValueError: No attribute 'spansUV' on pl
- query out_spans: Maya (1, 3), ours not reached

- note: reverseSurface is not in the kit's cmds shim: run through the harness stand-in allset.surface_reverse (Surfaces > Reverse Direction)

### 669_ns_insert_isoparm: FAIL

Surfaces > Insert Isoparms (insertKnotSurface -d 0 -p 0.5) on a NURBS plane: one more U span.

Issues: #114, #138

- unsupported: insertKnotSurface
- query out_spans: Maya (3, 2), ours not reached
- plShape spans: Maya (3, 2), ours (2, 2)
- plShape cv_counts: Maya (6, 5), ours (5, 5)

### 670_ns_point_on_surface: FAIL

pointOnSurface -u 0.3 -v 0.6 on a NURBS sphere: position, normalized normal, tangents.

Issues: #114, #138

- unsupported: pointOnSurface
- query out_nn: Maya (-0.9712, -0.1077, -0.2124), ours not reached
- query out_ntu: Maya (0.2381, -0.4411, -0.8653), ours not reached
- query out_ntv: Maya (3.07e-15, -0.892, 0.4521), ours not reached
- query out_p: Maya (-1.9433, -0.2087, -0.4095), ours not reached
- ballShape: same CVs, different CV order (48 of 56)

### 671_ns_point_on_surface_param: FAIL

pointOnSurface -top 1 (turnOnPercentage) at 0.5 0.5 on a NURBS cylinder (radius 2, 8 sections, 2 spans).

Issues: #114, #138

- unsupported: pointOnSurface
- query out_n: Maya (-1, 0, 8.501e-16), ours not reached
- query out_p: Maya (-2, 0, 7.216e-16), ours not reached

### 672_nt_n2p_general: FAIL

nurbsToPoly -f 2 (general) -pt 1 (quads) -un 3 -vn 3 -ut 1 -vt 1 (per span # of isoparms) of a NURBS sphere.

Issues: #114

- query out_counts: Maya {'vertex': 162, 'face': 160}, ours {'vertex': 896, 'face': 864}
- nurbsToPolyShape1 vertices: Maya 162, ours 896
- nurbsToPolyShape1 edges: Maya 320, ours 1760
- nurbsToPolyShape1 faces: Maya 160, ours 864
- nurbsToPolyShape1 bounding box: Maya (-2, -2, -2, 2, 2, 2), ours (-2, -1.9965, -1.9965, 2, 1.9965, 1.9965)
- ballShape: same CVs, different CV order (48 of 56)

### 673_nt_n2p_count_tris: FAIL

nurbsToPoly -f 0 (count) -pt 0 (triangles) -pc 200 of a NURBS sphere.

Issues: #114

- query out_counts: Maya {'vertex': 90, 'face': 176}, ours {'vertex': 896, 'face': 1728}
- nurbsToPolyShape1 vertices: Maya 90, ours 896
- nurbsToPolyShape1 edges: Maya 264, ours 2624
- nurbsToPolyShape1 faces: Maya 176, ours 1728
- nurbsToPolyShape1 bounding box: Maya (-2, -1.9481, -1.9689, 2, 1.9481, 1.8873), ours (-2, -1.9965, -1.9965, 2, 1.9965, 1.9965)
- ballShape: same CVs, different CV order (48 of 56)

### 674_nt_n2p_standard_chord: FAIL

nurbsToPoly -f 1 (standard fit) -ch 1 -cht 0.1 -ucr 0 -chr 0.9 of a NURBS sphere.

Issues: #114

- query out_counts: Maya {'vertex': 200, 'face': 216}, ours {'vertex': 896, 'face': 864}
- nurbsToPolyShape1 vertices: Maya 200, ours 896
- nurbsToPolyShape1 edges: Maya 414, ours 1760
- nurbsToPolyShape1 faces: Maya 216, ours 864
- nurbsToPolyShape1 bounding box: Maya (-2, -1.9687, -2, 2, 1.9687, 2), ours (-2, -1.9965, -1.9965, 2, 1.9965, 1.9965)
- ballShape: same CVs, different CV order (48 of 56)

### 675_nt_n2p_general_uniform: FAIL

nurbsToPoly -f 2 -ut 3 -vt 3 (general, # of isoparms in 3D) -un 6 -vn 6 of a NURBS plane.

Issues: #114

- query out_counts: Maya {'vertex': 169, 'face': 144}, ours {'vertex': 400, 'face': 361}
- nurbsToPolyShape1 vertices: Maya 169, ours 400
- nurbsToPolyShape1 edges: Maya 312, ours 760
- nurbsToPolyShape1 faces: Maya 144, ours 361

### 680_xm_spin_edge: FAIL

Edit Mesh > Spin Edge Forward (polySpinEdge -off 1) of the inner edge e[3] of a 2 x 2 plane.

Issues: #321

- plShape: 4 faces differ in their vertices
-   face 0: Maya [2, 3, 0, 1], ours [1, 2, 5, 0]
-   face 1: Maya [3, 2, 5, 4], ours [3, 4, 7, 6]
-   face 2: Maya [3, 4, 7, 6], ours [4, 5, 8, 7]
-   face 3: Maya [4, 5, 8, 7], ours [0, 5, 4, 3]
- plShape: edges differ (different topology)

- note: polySpinEdge is not in the kit's cmds shim: run through the harness stand-in mesh.edge_rotate (Edit Mesh > Spin Edge Forward / Backward)
- note: ls -sl: Maya ['pl', 'pl.e[3]'], ours ['pl']

### 681_xm_spin_edge_back: FAIL

Edit Mesh > Spin Edge Backward (polySpinEdge -off 1 -rev 1) of e[3] on a 2 x 2 plane.

Issues: #321

- plShape: 4 faces differ in their vertices
-   face 0: Maya [0, 5, 4, 3], ours [3, 2, 5, 4]
-   face 1: Maya [5, 0, 1, 2], ours [3, 4, 7, 6]
-   face 2: Maya [3, 4, 7, 6], ours [4, 5, 8, 7]
-   face 3: Maya [4, 5, 8, 7], ours [0, 1, 2, 3]
- plShape: edges differ (different topology)

- note: polySpinEdge is not in the kit's cmds shim: run through the harness stand-in mesh.edge_rotate (Edit Mesh > Spin Edge Forward / Backward)
- note: ls -sl: Maya ['pl', 'pl.e[3]'], ours ['pl']

### 682_xm_move_vertex_t: FAIL

polyMoveVertex -t 0 1 0 (world translate) on cube vertex 2 (Transform Component node).

Issues: #321

- query out_p: Maya (5.551e-17, 1.5, 0.7071), ours (0, 0.5, -0.2929)
- boxShape: 1 of 8 vertices differ (max 1.414 cm)
-   vertex 2: Maya (5.551e-17, 1.5, 0.7071), ours (0, 0.5, -0.2929)

- note: polyMoveVertex is not in the kit's cmds shim: run through the harness stand-in allset.transform_component (Edit Mesh > Transform)
- note: ls -sl: Maya ['box', 'box.vtx[2]'], ours ['box']

### 683_xm_move_vertex_local: PASS

polyMoveVertex -ltz 0.5 (local translate along the vertex normal) on cube vertices 2 and 3.

Issues: #321


- note: polyMoveVertex is not in the kit's cmds shim: run through the harness stand-in allset.transform_component (Edit Mesh > Transform)
- note: ls -sl: Maya ['box', 'box.vtx[2:3]'], ours ['box']

### 684_xm_move_edge_local: PASS

polyMoveEdge -ltz 0.5 (Transform Component, local Z = along the edge normal) on cube edge e[1].

Issues: #321


- note: polyMoveEdge is not in the kit's cmds shim: run through the harness stand-in allset.transform_component (Edit Mesh > Transform)
- note: ls -sl: Maya ['box', 'box.e[1]'], ours ['box']

### 685_xm_move_facet_local: PASS

polyMoveFacet -ltz 1 (Transform Component along the face normal) on the top face of a rotated cube.

Issues: #321


- note: polyMoveFacet is not in the kit's cmds shim: run through the harness stand-in allset.transform_component (Edit Mesh > Transform)
- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 686_xm_move_facet_scale: PASS

polyMoveFacet -ls 0.5 0.5 1 (local scale) plus -ltz 0.5 on the top face of a cube.

Issues: #321


- note: polyMoveFacet is not in the kit's cmds shim: run through the harness stand-in allset.transform_component (Edit Mesh > Transform)
- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 687_xm_move_facet_world_scale: FAIL

polyMoveFacet -s 2 1 2 -pvt 0 0.5 0 (world scale about the face centre) on the top face.

Issues: #321

- boxShape: 4 of 8 vertices differ (max 0.5 cm)
-   vertex 4: Maya (-1, 0.5, -1), ours (-1, 0.5, -0.5)
-   vertex 5: Maya (1, 0.5, -1), ours (1, 0.5, -0.5)
-   vertex 2: Maya (-1, 0.5, 1), ours (-1, 0.5, 0.5)
-   vertex 3: Maya (1, 0.5, 1), ours (1, 0.5, 0.5)

- note: polyMoveFacet is not in the kit's cmds shim: run through the harness stand-in allset.transform_component (Edit Mesh > Transform)
- note: ls -sl: Maya ['box', 'box.f[1]'], ours ['box']

### 688_xm_slide_edge: FAIL

Edge slide (polySlideEdge -ed 0.25 -d 1, relative) of the middle vertical edges (e[3], e[8], e[13]) of a 2 x 3 plane.

Issues: #262, #391

- query out_p: Maya (-0.5, -7.401e-17, 0.3333), ours (-0.25, 0, 0.3333)
- plShape: 2 of 12 vertices differ (max 0.25 cm)
-   vertex 7: Maya (-0.5, 7.401e-17, -0.3333), ours (-0.25, 2.517e-08, -0.3333)
-   vertex 4: Maya (-0.5, -7.401e-17, 0.3333), ours (-0.25, -2.517e-08, 0.3333)
- plShape history: Maya polyPlane1, ours (none)

- note: polySlideEdge is not in the kit's cmds shim: run through the harness stand-in allset.slide_edge (Mesh Tools > Slide Edge)

### 689_xm_slide_edge_abs: FAIL

polySlideEdge -a (absolute) -ed 0.2 -d 1 of the middle vertical edges of a 2 x 3 plane.

Issues: #262, #391

- unsupported: Invalid flag 'absolute'
- plShape: 4 of 12 vertices differ (max 0.4 cm)
-   vertex 7: Maya (-0.4, 7.401e-17, -0.3333), ours (0, 2.517e-08, -0.3333)
-   vertex 4: Maya (-0.4, -7.401e-17, 0.3333), ours (0, -2.517e-08, 0.3333)
-   vertex 1: Maya (-0.2, -2.22e-16, 1), ours (0, -7.55e-08, 1)
-   vertex 10: Maya (-0.2, 2.22e-16, -1), ours (0, 7.55e-08, -1)

- note: polySlideEdge is not in the kit's cmds shim: run through the harness stand-in allset.slide_edge (Mesh Tools > Slide Edge)

### 690_xm_extrude_kft_off_div: PASS

polyExtrudeFacet -kft 0 -divisions 2 -ltz 1 on two adjacent cube faces (top and right).

Issues: #184, #418


### 691_xm_extrude_kft_on_div: PASS

polyExtrudeFacet -kft 1 -divisions 3 -ltz 1.5 on two adjacent cube faces.

Issues: #184, #418


### 692_xm_bevel_mitering_uniform: FAIL

polyBevel3 -mitering 1 (uniform) -segments 2 -fraction 0.3 on all edges of a cube.

Issues: #149, #213

- boxShape: same shape, different vertex order (40 of 48 vertices; Maya->ours 0->5, 1->0, 2->3, 3->1, 5->2, 6->9, 8->10, 9->8, 10->11, 11->6)
- boxShape: same faces, different face ids (38 of 38 faces; Maya->ours 0->28, 1->29, 2->9, 3->8, 4->17, 5->16, 6->30, 7->31, 8->19, 9->18, 10->21, 11->20, 12->11, 13->10, 14->23, 15->22, 16->)
- boxShape: same edges, different edge ids (82 of 84 edges)

### 693_xm_bevel_mitering_patch: FAIL

polyBevel3 -mitering 2 (patch) -segments 2 on the three edges at one cube corner.

Issues: #149, #213

- boxShape: same shape, different vertex order (11 of 19 vertices; Maya->ours 4->9, 5->4, 6->7, 7->5, 9->6, 10->11, 11->10, 14->15, 15->14, 16->18)
- boxShape: same faces, different face ids (7 of 13 faces; Maya->ours 0->5, 1->6, 3->1, 5->3, 6->8, 8->9, 9->0)
- boxShape: same edges, different edge ids (28 of 30 edges)

### 694_xm_bevel_chamfer_off: FAIL

polyBevel3 -chamfer 0 -segments 2 -fraction 0.4 on cube edge e[4].

Issues: #368

- boxShape: same shape, different vertex order (4 of 12 vertices; Maya->ours 6->7, 7->6, 10->11, 11->10)
- boxShape: same faces, different face ids (7 of 8 faces; Maya->ours 0->5, 1->0, 2->1, 3->6, 4->3, 5->2, 6->4)
- boxShape: same edges, different edge ids (12 of 18 edges)

### 695_xm_bevel_chamfer_off_3seg: FAIL

polyBevel3 -chamfer 0 -segments 3 -depth 1 on the four top edges of a cube.

Issues: #368

- boxShape: same shape, different vertex order (18 of 24 vertices; Maya->ours 4->5, 5->8, 6->7, 7->6, 8->4, 10->11, 11->12, 12->13, 13->10, 14->15)
- boxShape: same faces, different face ids (21 of 22 faces; Maya->ours 1->4, 2->3, 3->2, 4->1, 5->18, 6->17, 7->21, 8->20, 9->19, 10->13, 11->14, 12->16, 13->15, 14->12, 15->11, 16->10, 17->9)
- boxShape: same edges, different edge ids (38 of 44 edges)

### 696_xm_cut: FAIL

Mesh Tools > Cut Faces (polyCut -pc 0 0.2 0 -ro 0 0 20) through a cube: faces split, nothing deleted.

- unsupported: polyCut
- query out_counts: Maya {'vertex': 12, 'face': 10}, ours not reached
- query out_node: Maya ('polyCut1'), ours not reached
- boxShape vertices: Maya 12, ours 8
- boxShape edges: Maya 20, ours 12
- boxShape faces: Maya 10, ours 6
- boxShape history: Maya polyCut1, polyCube1, ours polyCube1

### 697_xm_cut_delete: FAIL

polyCut -df 1 (delete cut faces) through a cube at y 0.1 rotated 90 about X (cut plane faces Y).

- unsupported: polyCut
- query out_counts: Maya {'vertex': 8, 'face': 5}, ours not reached
- boxShape faces: Maya 5, ours 6
- boxShape: 6 of 8 vertices differ (max 1.414 cm)
-   vertex 2: Maya (-0.5, -0.5, -0.5), ours (-0.5, 0.5, 0.5)
-   vertex 3: Maya (0.5, -0.5, -0.5), ours (0.5, 0.5, 0.5)
-   vertex 4: Maya (-0.5, 0.1, 0.5), ours (-0.5, 0.5, -0.5)
-   vertex 5: Maya (0.5, 0.1, 0.5), ours (0.5, 0.5, -0.5)
-   vertex 6: Maya (-0.5, 0.1, -0.5), ours (-0.5, -0.5, -0.5)
-   vertex 7: Maya (0.5, 0.1, -0.5), ours (0.5, -0.5, -0.5)
- boxShape history: Maya polyCut1, polyCube1, ours polyCube1

### 698_xm_project_curve: FAIL

Mesh Tools > Project Curve on Mesh (polyProjectCurve -d 0 -1 0) of a line over a plane: curve count.

- unsupported: polyProjectCurve
- query out_nodes: Maya ('polyProjectionCurve1', 'polyProjectCurve1'), ours not reached
- transforms missing in ours: polyProjectionCurve1, polyProjectionCurve1_1
- NURBS polyProjectionCurve1_Shape1 (polyProjectionCurve1_1) missing in ours
- selection: Maya ['polyProjectionCurve1'], ours ['line']

### 699_xm_duplicate_edge: FAIL

Mesh Tools > Offset Edge Loop (polyDuplicateEdge -of 0.5) of the middle loop of a 2-high cylinder.

Issues: #321

- cylShape: same shape, different vertex order (15 of 40 vertices; Maya->ours 24->25, 25->39, 26->37, 27->35, 28->33, 29->31, 30->29, 31->27, 32->26, 33->28)
- cylShape: same faces, different face ids (23 of 34 faces; Maya->ours 0->19, 1->21, 2->23, 3->25, 4->27, 5->29, 6->31, 7->33, 18->7, 19->6, 20->5, 21->4, 22->3, 23->2, 24->1, 25->0, 26->20, )
- cylShape: same edges, different edge ids (33 of 72 edges)

- note: polyDuplicateEdge is not in the kit's cmds shim: run through the harness stand-in allset.offset_edge_loop (Mesh Tools > Offset Edge Loop)
- note: ls -sl: Maya ['cyl', 'cyl.e[8:15]'], ours ['cyl']

### 700_xm_duplicate_edge_quarter: FAIL

polyDuplicateEdge -of 0.25 of one vertical edge of a 2 x 2 plane (a single edge offset).

Issues: #321

- plShape: same shape, different vertex order (3 of 13 vertices; Maya->ours 9->10, 10->12, 12->9)
- plShape: same faces, different face ids (6 of 7 faces; Maya->ours 0->4, 2->5, 3->2, 4->0, 5->6, 6->3)
- plShape: same edges, different edge ids (10 of 19 edges)

- note: polyDuplicateEdge is not in the kit's cmds shim: run through the harness stand-in allset.offset_edge_loop (Mesh Tools > Offset Edge Loop)
- note: ls -sl: Maya ['pl', 'pl.e[3]'], ours ['pl']

### 701_xm_merge_edge: FAIL

polyMergeEdge (Merge Edge Tool) of the touching border edges of two combined 1 x 1 planes.

- unsupported: polyMergeEdge
- query out_counts: Maya {'vertex': 6, 'edge': 7, 'face': 2}, ours not reached
- mergedShape vertices: Maya 6, ours 8
- mergedShape edges: Maya 7, ours 8
- mergedShape history: Maya polyMergeEdge1, ours (none)

### 702_xm_merge_edge_first: FAIL

polyMergeEdge -mm 0 (to the first edge) of two border edges 0.5 apart.

- unsupported: polyMergeEdge
- query out_counts: Maya {'vertex': 6, 'edge': 7, 'face': 2}, ours not reached
- mergedShape vertices: Maya 6, ours 8
- mergedShape edges: Maya 7, ours 8
- mergedShape history: Maya polyMergeEdge1, ours (none)

### 703_xm_bridge_blend_taper: FAIL

Edit Mesh > Bridge (polyBridgeEdge -curveType 1 blend -divisions 3 -taper 0.5) across a cylinder's removed middle row.

Issues: #337

- cylShape: same shape, different vertex order (24 of 56 vertices; Maya->ours 32->55, 33->52, 34->49, 35->46, 36->43, 37->40, 38->37, 39->32, 40->54, 41->51)
- cylShape: same faces, different face ids (31 of 50 faces; Maya->ours 18->29, 19->32, 20->35, 21->38, 22->41, 23->44, 24->47, 25->26, 26->24, 27->23, 28->22, 29->21, 30->20, 31->19, 32->18, )
- cylShape: same edges, different edge ids (56 of 104 edges)

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 704_xm_bridge_linear_div: FAIL

polyBridgeEdge -curveType 0 (linear) -divisions 2 -twist 0 across a cylinder's removed middle row.

Issues: #337

- cylShape: same shape, different vertex order (14 of 48 vertices; Maya->ours 32->47, 33->45, 34->43, 35->41, 36->39, 38->35, 39->32, 40->46, 41->44, 43->40)
- cylShape: same faces, different face ids (23 of 42 faces; Maya->ours 18->28, 19->30, 20->32, 21->34, 22->36, 23->38, 24->40, 25->26, 26->24, 27->23, 28->22, 29->21, 30->20, 31->19, 32->18, )
- cylShape: same edges, different edge ids (32 of 88 edges)

- note: ls -sl: Maya ['cyl', 'cyl.e[8:23]'], ours ['cyl']

### 705_xm_bridge_smooth_path: FAIL

polyBridgeEdge -curveType 2 (smooth path + curve, no curve given) -divisions 4 -taper 1.5.

Issues: #337

- transforms missing in ours: curve1
- transforms only in ours: cyl_BridgeCurve
- cylShape: 32 of 64 vertices differ (max 3.124 cm)
-   vertex 54: Maya (1.62, 0.1587, -1.848e-08), ours (-1.488, -0.1587, -9.914e-09)
-   vertex 41: Maya (-1.1455, -0.1587, -1.1455), ours (1.0522, 0.1587, 1.0522)
-   vertex 35: Maya (-1.0253, -0.529, 1.0253), ours (0.9588, 0.529, -0.9588)
-   vertex 53: Maya (1.1455, 0.1587, 1.1455), ours (-1.488, 0.1587, 1.355e-08)
-   vertex 42: Maya (-1.62, -0.1587, -1.848e-08), ours (1.0522, -0.1587, 1.0522)
-   vertex 55: Maya (1.1455, 0.1587, -1.1455), ours (-1.356, -0.529, -3.835e-08)
-   vertex 40: Maya (-3.695e-08, -0.1587, -1.62), ours (0.9588, 0.529, 0.9588)
-   vertex 60: Maya (-2.682e-08, 0.529, 1.45), ours (-1.589e-09, 0.529, -1.356)
-   ... 24 more

- note: ls -sl: Maya ['cyl', 'cylShape.e[8:23]'], ours ['cyl']

### 706_xm_fill_hole_both_caps: FAIL

Mesh > Fill Hole (polyCloseBorder) on a cylinder with both caps deleted: two 8-sided faces.

Issues: #337, #463

- cylShape: same faces in the same order, 2 start at another corner

- note: ls -sl: Maya ['cyl', 'cyl.e[0:15]'], ours ['cyl']

### 707_xm_fill_hole_one_edge: FAIL

Fill Hole with only one border edge of the bottom hole selected (fills that hole only).

Issues: #337, #463

- cylShape: same faces in the same order, 1 start at another corner

- note: ls -sl: Maya ['cyl', 'cyl.e[0:7]'], ours ['cyl']

### 708_xm_fill_hole_plane_object: FAIL

Fill Hole on a whole 3 x 3 plane with its centre face deleted: inner hole and outer border both filled.

Issues: #337, #463

- plShape: same faces in the same order, 1 start at another corner

- note: ls -sl: Maya ['pl', 'pl.e[0:2]', 'pl.e[4]', 'pl.e[6]', 'pl.e[8:10]', 'pl.e[12:13]', 'pl.e[15:16]', 'pl.e[20:23]'], ours ['pl']

### 709_xm_fill_hole_inner_edges: FAIL

Fill Hole with the 4 edges of a plane's inner hole selected: only the hole is filled.

Issues: #337, #463

- unsupported: polySelectConstraint
- query out_counts: Maya {'vertex': 16, 'face': 9}, ours not reached
- query out_inner: Maya ('pl.e[9]', 'pl.e[10]', 'pl.e[12]', 'pl.e[16]'), ours not reached
- plShape faces: Maya 9, ours 8
- plShape history: Maya polyCloseBorder1, deleteComponent1, polyPlane1, ours deleteComponent1, polyPlane1

- note: ls -sl: Maya ['pl.e[9:10]', 'pl.e[12]', 'pl.e[16]'], ours ['pl.e[0:23]']

### 710_xs_constraint_angle_edges: FAIL

polySelectConstraint -m 3 -t 0x8000 -a 1 -ab 80 100 (edges whose faces meet at 80-100 deg) on a cylinder.

Issues: #435

- unsupported: polySelectConstraint
- query out_n: Maya 16, ours not reached
- query out_sel: Maya ('cyl.e[0]', 'cyl.e[1]', 'cyl.e[2]', 'cyl.e[3]', 'cyl.e[4]', 'cyl.e[5]', 'cyl.e[6]', 'cyl.e[7]', 'cyl.e[8]', 'cyl.e[9]', 'cyl.e[10]', 'cyl.e[11]', 'cyl.e[12]', 'cyl.e[13]', 'cyl.e[14]', 'cyl.e[15]'), ours not reached

- note: ls -sl: Maya ['cyl.e[0:15]'], ours ['cyl']

### 711_xs_constraint_orient: FAIL

polySelectConstraint -m 3 -t 8 -o 1 -oa 0 1 0 -ob 0 30 (faces facing up within 30 deg, orientation constraint) on a sphere.

Issues: #435

- unsupported: polySelectConstraint
- query out_n: Maya 8, ours not reached
- query out_sel: Maya ('ball.f[40]', 'ball.f[41]', 'ball.f[42]', 'ball.f[43]', 'ball.f[44]', 'ball.f[45]', 'ball.f[46]', 'ball.f[47]'), ours not reached

- note: ls -sl: Maya ['ball.f[40:47]'], ours ['ball']

### 712_xs_constraint_border_edges: FAIL

polySelectConstraint -m 3 -t 0x8000 -w 1 (border edges) on a 4 x 4 plane.

- unsupported: polySelectConstraint
- query out_n: Maya 16, ours not reached
- query out_sel: Maya ('pl.e[0]', 'pl.e[1]', 'pl.e[2]', 'pl.e[4]', 'pl.e[6]', 'pl.e[8]', 'pl.e[10]', 'pl.e[17]', 'pl.e[19]', 'pl.e[26]', 'pl.e[28]', 'pl.e[35]', 'pl.e[36]', 'pl.e[37]', 'pl.e[38]', 'pl.e[39]'), ours not reached

- note: ls -sl: Maya ['pl.e[0:2]', 'pl.e[4]', 'pl.e[6]', 'pl.e[8]', 'pl.e[10]', 'pl.e[17]', 'pl.e[19]', 'pl.e[26]', 'pl.e[28]', 'pl.e[35:39]'], ours ['pl']

### 713_xs_constraint_border_verts: FAIL

polySelectConstraint -m 3 -t 1 -w 2 (inside vertices, not on a border) on a 4 x 4 plane.

- unsupported: polySelectConstraint
- query out_n: Maya 9, ours not reached
- query out_sel: Maya ('pl.vtx[6]', 'pl.vtx[7]', 'pl.vtx[8]', 'pl.vtx[11]', 'pl.vtx[12]', 'pl.vtx[13]', 'pl.vtx[16]', 'pl.vtx[17]', 'pl.vtx[18]'), ours not reached

- note: ls -sl: Maya ['pl.vtx[6:8]', 'pl.vtx[11:13]', 'pl.vtx[16:18]'], ours ['pl']

### 714_xs_constraint_area: FAIL

polySelectConstraint -m 3 -t 8 -ga 1 -gab 0 0.3 (faces with area up to 0.3) on a sphere.

- unsupported: polySelectConstraint
- query out_n: Maya 32, ours not reached
- query out_sel: Maya ('ball.f[0]', 'ball.f[1]', 'ball.f[2]', 'ball.f[3]', 'ball.f[4]', 'ball.f[5]', 'ball.f[6]', 'ball.f[7]', 'ball.f[24]', 'ball.f[25]', 'ball.f[26]', 'ball.f[27]', 'ball.f[28]', 'ball.f[29]', 'ball.f[30]', 'ball.f[31]', 'ball.f[32]', 'ball.f[33]', 'ball.f[34]', 'ball.f[35]', 'ball.f[36]', 'ball.f[37]', 'ball.f[38]', 'ball.f[39]', 'ball.f[40]', 'ball.f[41]', 'ball.f[42]', 'ball.f[43]', 'ball.f[44]', 'ball.f[45]', 'ball.f[46]', 'ball.f[47]'), ours not reached

- note: ls -sl: Maya ['ball.f[0:7]', 'ball.f[24:47]'], ours ['ball']

### 715_xs_constraint_order: FAIL

polySelectConstraint -m 3 -t 1 -order 1 -orb 8 8 (vertices with 8 edges: the poles) on a sphere.

- unsupported: polySelectConstraint
- query out_n: Maya 2, ours not reached
- query out_sel: Maya ('ball.vtx[40]', 'ball.vtx[41]'), ours not reached

- note: ls -sl: Maya ['ball.vtx[40:41]'], ours ['ball']

### 716_xs_constraint_sides: FAIL

polySelectConstraint -m 3 -t 8 -sz 1 (triangles) on a sphere: the pole faces.

- unsupported: polySelectConstraint
- query out_n: Maya 16, ours not reached
- query out_sel: Maya ('ball.f[32]', 'ball.f[33]', 'ball.f[34]', 'ball.f[35]', 'ball.f[36]', 'ball.f[37]', 'ball.f[38]', 'ball.f[39]', 'ball.f[40]', 'ball.f[41]', 'ball.f[42]', 'ball.f[43]', 'ball.f[44]', 'ball.f[45]', 'ball.f[46]', 'ball.f[47]'), ours not reached

- note: ls -sl: Maya ['ball.f[32:47]'], ours ['ball']

### 717_xs_hard_edges: FAIL

Select > Select Hard Edges (polySelectConstraint -m 3 -t 0x8000 -sm 1) on a cylinder (caps hard, sides soft).

- unsupported: polySelectConstraint
- query out_n: Maya 24, ours not reached
- query out_sel: Maya ('cyl.e[0]', 'cyl.e[1]', 'cyl.e[2]', 'cyl.e[3]', 'cyl.e[4]', 'cyl.e[5]', 'cyl.e[6]', 'cyl.e[7]', 'cyl.e[8]', 'cyl.e[9]', 'cyl.e[10]', 'cyl.e[11]', 'cyl.e[12]', 'cyl.e[13]', 'cyl.e[14]', 'cyl.e[15]', 'cyl.e[16]', 'cyl.e[17]', 'cyl.e[18]', 'cyl.e[19]', 'cyl.e[20]', 'cyl.e[21]', 'cyl.e[22]', 'cyl.e[23]'), ours not reached

- note: ls -sl: Maya ['cyl.e[0:23]'], ours ['cyl']

### 718_xs_mesh_border_mel: FAIL

Select > Select Border Edge Tool's batch form: Select > Select Borders (polySelectConstraint -m 2 -t 0x8000 -w 1 on all edges) of a plane with a hole.

Issues: #463

- unsupported: polySelectConstraint
- query out_n: Maya 16, ours not reached
- query out_sel: Maya ('pl.e[0]', 'pl.e[1]', 'pl.e[2]', 'pl.e[4]', 'pl.e[6]', 'pl.e[8]', 'pl.e[9]', 'pl.e[10]', 'pl.e[12]', 'pl.e[13]', 'pl.e[15]', 'pl.e[16]', 'pl.e[20]', 'pl.e[21]', 'pl.e[22]', 'pl.e[23]'), ours not reached

- note: ls -sl: Maya ['pl.e[0:2]', 'pl.e[4]', 'pl.e[6]', 'pl.e[8:10]', 'pl.e[12:13]', 'pl.e[15:16]', 'pl.e[20:23]'], ours ['pl.e[0:23]']

### 719_xs_constraint_length: FAIL

polySelectConstraint -m 3 -t 0x8000 -l 1 -lb 1.5 3 (edges 1.5-3 long) on a 1 x 2 x 3 box.

- unsupported: polySelectConstraint
- query out_n: Maya 8, ours not reached
- query out_sel: Maya ('box.e[4]', 'box.e[5]', 'box.e[6]', 'box.e[7]', 'box.e[8]', 'box.e[9]', 'box.e[10]', 'box.e[11]'), ours not reached

- note: ls -sl: Maya ['box.e[4:11]'], ours ['box']

### 720_xs_uvset_create: FAIL

UV Set Editor > New (polyUVSet -create -uvSet map2): sets listed, current stays map1.

- query out_cur: Maya ('map1'), ours ('map2')
- boxShape history: Maya createUVSet1, polyCube1, ours polyCube1

- note: polyUVSet is not in the kit's cmds shim: run through the harness stand-in mesh.uv_texture_add / remove (UV Set Editor)

### 721_xs_uvset_rename: PASS

polyUVSet -rename -uvSet map1 -newUVSet baseUV.


- note: polyUVSet is not in the kit's cmds shim: run through the harness stand-in mesh.uv_texture_add / remove (UV Set Editor)

### 722_xs_uvset_copy: FAIL

polyUVSet -copy -uvSet map1 -newUVSet map3: new set with map1's UVs (made current: per-corner UVs compared).

- boxShape history: Maya copyUVSet1, polyCube1, ours polyCube1

- note: polyUVSet is not in the kit's cmds shim: run through the harness stand-in mesh.uv_texture_add / remove (UV Set Editor)

### 723_xs_uvset_delete: FAIL

polyUVSet -create map2 then -delete map2: back to map1 only.

- boxShape history: Maya deleteUVSet1, createUVSet1, polyCube1, ours polyCube1

- note: polyUVSet is not in the kit's cmds shim: run through the harness stand-in mesh.uv_texture_add / remove (UV Set Editor)

### 724_xs_uvset_current: FAIL

polyUVSet -currentUVSet -uvSet map2 then query current and perInstance-less list.

- query out_count: Maya 0, ours 14
- boxShape history: Maya createUVSet1, polyCube1, ours polyCube1

- note: polyUVSet is not in the kit's cmds shim: run through the harness stand-in mesh.uv_texture_add / remove (UV Set Editor)

### 730_xo_freeze_normals: FAIL

Modify > Freeze Transformations with Normals (makeIdentity -a 1 -t 1 -r 1 -s 1 -n 1) of a rotated, non-uniformly scaled cube.

- query out_frozen: Maya (True, True, True), ours (False, False, False)

- note: polyNormalPerVertex is not in the kit's cmds shim: run through the harness stand-in allset.lock_normals / set_vertex_normal (Mesh Display)

### 731_xo_freeze_normals_n2: PASS

makeIdentity -a 1 -n 2 (freeze normals only for non-rigid) of a uniformly scaled, rotated cube.


- note: polyNormalPerVertex is not in the kit's cmds shim: run through the harness stand-in allset.lock_normals / set_vertex_normal (Mesh Display)

### 732_xo_lock_normals: FAIL

Mesh Display > Lock Normals (polyNormalPerVertex -fn 1) on cube vertices 0-3, then move a vertex: locked normals stay.

Issues: #342

- query out_frozen: Maya (True, True, True, True, True, True, True, True, True, True, True, True, False, False, False, False, False, False, False, False, False, False, False, False), ours (False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False)
- boxShape: vertex normals differ on 1 of 6 faces
-   face 1 normals: Maya ((0, 1, 0), (0, 1, 0), (0.2357, 0.9428, -0.2357), (0.2357, 0.9428, -0.2357)), ours ((0.2357, 0.9428, -0.2357), (0.2357, 0.9428, -0.2357), (0.2357, 0.9428, -0.2357), (0.2357, 0.9428, -0.2357))

- note: polyNormalPerVertex is not in the kit's cmds shim: run through the harness stand-in allset.lock_normals / set_vertex_normal (Mesh Display)

### 733_xo_unlock_normals: FAIL

Set normal (polyNormalPerVertex -xyz 0 1 0) on vertex 2 then Unlock Normals (-ufn 1): back to face normals.

Issues: #342

- query out_locked: Maya (True, True, True), ours (True, False, True)
- boxShape history: Maya polyNormalPerVertex1, polyCube1, ours polyNormalPerVertex2, polyNormalPerVertex1, polyCube1

- note: polyNormalPerVertex is not in the kit's cmds shim: run through the harness stand-in allset.lock_normals / set_vertex_normal (Mesh Display)

### 734_xo_set_normal_xyz: PASS

polyNormalPerVertex -xyz 0 1 0 on the top vertices of a cube: a flat-shaded top look (locked).

Issues: #342


- note: polyNormalPerVertex is not in the kit's cmds shim: run through the harness stand-in allset.lock_normals / set_vertex_normal (Mesh Display)

### 735_xo_transfer_positions_component: FAIL

Mesh > Transfer Attributes, positions by component (transferAttributes -pos 1 -spa 3) between same-topology planes.

- unsupported: Invalid flag 'transferPositions'
- query out_node: Maya ('transferAttributes1'), ours not reached
- query out_p: Maya (0, 1, 6), ours not reached
- dstShape: 2 of 25 vertices differ (max 1 cm)
-   vertex 12: Maya (0, 1, 6), ours (0, -4.53e-07, 6)
-   vertex 6: Maya (-1, -0.5, 7), ours (-1, -5.285e-07, 7)
- dstShape history: Maya transferAttributes1, polyPlane2, polyPlane1, ours polyPlane2

- note: transferAttributes is not in the kit's cmds shim: run through the harness stand-in Data Transfer modifier (Mesh > Transfer Attributes)

### 736_xo_transfer_positions_world: FAIL

transferAttributes -pos 1 -spa 0 (world, closest point) from a radius-1 sphere onto an overlapping radius-1.5 sphere.

- unsupported: Invalid flag 'transferPositions'
- query out_p: Maya (0.3279, -0.8588, -0.3279), ours not reached
- dstShape: 42 of 42 vertices differ (max 0.5425 cm)
-   vertex 8: Maya (0.5808, -0.4926, -0.5808), ours (0.9186, -0.75, -0.9186)
-   vertex 24: Maya (0.5808, 0.4926, -0.5808), ours (0.9186, 0.75, -0.9186)
-   vertex 30: Maya (0.5808, 0.4926, 0.5808), ours (0.9186, 0.75, 0.9186)
-   vertex 10: Maya (-0.5808, -0.4926, -0.5808), ours (-0.9186, -0.75, -0.9186)
-   vertex 28: Maya (-0.5808, 0.4926, 0.5808), ours (-0.9186, 0.75, 0.9186)
-   vertex 12: Maya (-0.5808, -0.4926, 0.5808), ours (-0.9186, -0.75, 0.9186)
-   vertex 26: Maya (-0.5808, 0.4926, -0.5808), ours (-0.9186, 0.75, -0.9186)
-   vertex 14: Maya (0.5808, -0.4926, 0.5808), ours (0.9186, -0.75, 0.9186)
-   ... 34 more
- dstShape history: Maya transferAttributes1, polySphere2, polySphere1, ours polySphere2

- note: transferAttributes is not in the kit's cmds shim: run through the harness stand-in Data Transfer modifier (Mesh > Transfer Attributes)

### 737_xo_transfer_uvs: FAIL

transferAttributes -uvs 2 -spa 0 (UVs, world) from a planar-projected plane to an identical plane.

- query out_uv: Maya (0.25, 0.1), ours (0, 0)
- dstShape history: Maya transferAttributes1, polyPlane2, polyTweakUV1, polyPlane1, ours data_transfer1, polyPlane2

- note: transferAttributes is not in the kit's cmds shim: run through the harness stand-in Data Transfer modifier (Mesh > Transfer Attributes)

### 738_xo_poly_transfer_vertices: FAIL

polyTransfer -v 1 -ao src (vertex positions from an alternate object of the same topology).

- unsupported: polyTransfer
- query out_node: Maya ('polyTransfer1'), ours not reached
- query out_p: Maya (0, 1, 6), ours not reached
- dstShape: 2 of 25 vertices differ (max 1 cm)
-   vertex 12: Maya (0, 1, 6), ours (0, -4.53e-07, 6)
-   vertex 6: Maya (-1, -0.5, 7), ours (-1, -5.285e-07, 7)
- dstShape history: Maya polyTransfer1, polyPlane2, polyPlane1, ours polyPlane2

### 739_xo_poly_transfer_uvs: FAIL

polyTransfer -uv 1 -ao src (UVs only) from a plane whose UVs were moved.

- unsupported: polyTransfer
- query out_uv: Maya (1, 0.5), ours not reached
- dstShape: UVs differ on 4 of 4 faces
-   face 0 UVs: Maya ((0.5, 0), (1, 0), (1, 0.5), (0.5, 0.5)), ours ((0, 0), (0.5, 0), (0.5, 0.5), (0, 0.5))
-   face 1 UVs: Maya ((1, 0), (1.5, 0), (1.5, 0.5), (1, 0.5)), ours ((0.5, 0), (1, 0), (1, 0.5), (0.5, 0.5))
-   face 2 UVs: Maya ((0.5, 0.5), (1, 0.5), (1, 1), (0.5, 1)), ours ((0, 0.5), (0.5, 0.5), (0.5, 1), (0, 1))
-   face 3 UVs: Maya ((1, 0.5), (1.5, 0.5), (1.5, 1), (1, 1)), ours ((0.5, 0.5), (1, 0.5), (1, 1), (0.5, 1))
- dstShape history: Maya polyTransfer1, polyPlane2, polyTweakUV1, polyPlane1, ours polyPlane2

### 740_xo_smooth_exponential_c05: FAIL

Mesh > Smooth, exponential (polySmooth -mth 0 -dv 1 -c 0.5 continuity) of a cube.

- error in ours: RuntimeError: polySmooth: -continuity 0.5 is not supported (the kit uses 1.0)
- query out_counts: Maya {'vertex': 26, 'face': 24}, ours not reached
- boxShape vertices: Maya 26, ours 8
- boxShape edges: Maya 48, ours 12
- boxShape faces: Maya 24, ours 6
- boxShape history: Maya polySmoothFace1, polyCube1, ours polyCube1

- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 741_xo_smooth_linear: FAIL

Mesh > Smooth, linear (polySmooth -mth 1 -dv 1, 'Linear' method: quads from each n-gon, no rounding) of a cube.

- boxShape: same shape, different vertex order (18 of 26 vertices; Maya->ours 8->19, 9->18, 10->17, 11->16, 12->15, 13->14, 14->13, 15->12, 16->11, 17->10)
- boxShape: same faces, different face ids (23 of 24 faces; Maya->ours 0->3, 1->7, 2->11, 3->15, 4->19, 5->23, 6->21, 7->20, 8->22, 9->17, 10->16, 11->18, 12->13, 13->12, 15->9, 16->8, 17->10)
- boxShape: same edges, different edge ids (47 of 48 edges)

- note: ls -sl: Maya ['box', 'box.f[0:23]'], ours ['box']

### 742_xo_smooth_linear_dv2: FAIL

polySmooth -mth 1 -sl 2 of a 1 x 2 x 1 box (linear, two levels).

- query out_counts: Maya {'vertex': 98, 'face': 96}, ours {'vertex': 26, 'face': 24}
- boxShape vertices: Maya 98, ours 26
- boxShape edges: Maya 192, ours 48
- boxShape faces: Maya 96, ours 24
- boxShape bounding box: Maya (-0.4392, -0.8785, -0.4392, 0.4392, 0.8785, 0.4392), ours (-0.5, -1, -0.5, 0.5, 1, 0.5)

- note: ls -sl: Maya ['box', 'box.f[0:95]'], ours ['box']

### 743_xo_smooth_exp_keep_border_off: PASS

polySmooth -mth 0 -dv 1 -kb 0 (border not kept) of a 2 x 2 plane.


- note: ls -sl: Maya ['pl', 'pl.f[0:15]'], ours ['pl']

### 744_xo_smooth_exp_keep_border_on: PASS

polySmooth -mth 0 -dv 1 -kb 1 (keep border, default) of a 2 x 2 plane.


- note: ls -sl: Maya ['pl', 'pl.f[0:15]'], ours ['pl']

### 745_xo_reduce_30: FAIL

Mesh > Reduce (polyReduce -ver 1 -p 30) of a 20 x 20 sphere: counts and bounds.

- query out_counts: Maya {'vertex': 267, 'face': 326}, ours {'vertex': 268, 'face': 340}
- ballShape vertices: Maya 267, ours 268
- ballShape edges: Maya 591, ours 606
- ballShape faces: Maya 326, ours 340

### 746_xo_reduce_30_triangulate_off: FAIL

polyReduce -ver 1 -p 30 -kqw 1 (keep quads weight) of a 12 x 12 plane.

- query out_counts: Maya {'vertex': 110, 'face': 90}, ours {'vertex': 117, 'face': 103}
- plShape vertices: Maya 110, ours 117
- plShape edges: Maya 199, ours 219
- plShape faces: Maya 90, ours 103
- plShape history: Maya polyReduce1, polyTweak1, polyPlane1, ours polyReduce1, polyPlane1
