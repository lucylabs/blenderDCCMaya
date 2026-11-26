# Maya parity report

Generated 2026-11-25T02:57:55. Maya golden: Autodesk MAYA 2027.3 (recorded 2026-11-25T02:53:27).

Tolerances: {'pos': 0.0001, 'angle': 0.001, 'scale': 0.0001, 'matrix': 0.0001, 'uv': 0.0001, 'out': 0.001, 'normal': 0.001, 'weight': 0.001}. "adapter" = the command is missing from the kit's cmds shim and was run through the matching kit menu operator (blender_adapters.py).

| Scenario | Result | Differences | Path | Issues |
|---|---|---|---|---|
| 1600_dp_hide_geometry | UNVERIFIED | 7 | adapter |  |
| 1601_dp_hide_nurbssurfaces | UNVERIFIED | 2 | adapter |  |
| 1602_dp_hide_nurbscurves | UNVERIFIED | 2 | adapter |  |
| 1603_dp_hide_polygonsurfaces | UNVERIFIED | 5 | adapter |  |
| 1604_dp_hide_deforminggeometry | UNVERIFIED | 4 | adapter |  |
| 1605_dp_hide_kinematics | UNVERIFIED | 2 | adapter |  |
| 1606_dp_hide_joints | UNVERIFIED | 0 | adapter |  |
| 1607_dp_hide_ikhandles | UNVERIFIED | 2 | adapter |  |
| 1608_dp_hide_deformers | UNVERIFIED | 4 | adapter |  |
| 1609_dp_hide_lattices | UNVERIFIED | 2 | adapter |  |
| 1610_dp_hide_clusters | UNVERIFIED | 2 | adapter |  |
| 1611_dp_hide_nonlinears | UNVERIFIED | 2 | adapter |  |
| 1612_dp_hide_lights | UNVERIFIED | 2 | adapter |  |
| 1613_dp_hide_cameras | UNVERIFIED | 2 | adapter |  |
| 1614_dp_show_geometry | UNVERIFIED | 7 | adapter |  |
| 1615_dp_show_nurbssurfaces | UNVERIFIED | 2 | adapter |  |
| 1616_dp_show_nurbscurves | UNVERIFIED | 2 | adapter |  |
| 1617_dp_show_polygonsurfaces | UNVERIFIED | 5 | adapter |  |
| 1618_dp_show_deforminggeometry | UNVERIFIED | 4 | adapter |  |
| 1619_dp_show_kinematics | UNVERIFIED | 3 | adapter |  |
| 1620_dp_show_joints | UNVERIFIED | 2 | adapter |  |
| 1621_dp_show_ikhandles | UNVERIFIED | 2 | adapter |  |
| 1622_dp_show_deformers | UNVERIFIED | 4 | adapter |  |
| 1623_dp_show_lattices | UNVERIFIED | 2 | adapter |  |
| 1624_dp_show_clusters | UNVERIFIED | 2 | adapter |  |
| 1625_dp_show_nonlinears | UNVERIFIED | 2 | adapter |  |
| 1626_dp_show_last_hidden | UNVERIFIED | 4 | adapter |  |
| 1627_dp_joint_labels | PASS | 0 |  |  |
| 1629_df_blend_shape_add | FAIL | 1 |  |  |
| 1630_df_blend_shape_remove | FAIL | 1 |  |  |
| 1631_df_reset_lattice | PASS | 0 |  |  |
| 1632_df_remove_lattice_tweaks | PASS | 0 |  |  |
| 1633_df_wire_add | FAIL | 15 | unsupported |  |
| 1634_df_wire_remove | FAIL | 5 | unsupported |  |
| 1635_df_wire_reset | FAIL | 13 | unsupported |  |
| 1636_df_wire_dropoff_locator | FAIL | 7 |  |  |
| 1637_df_wrap_add_influence | FAIL | 8 | adapter |  |
| 1638_df_wrap_remove_influence | FAIL | 5 | adapter |  |
| 1640_df_pose_interpolator | UNVERIFIED | 2 | unsupported |  |
| 1641_ed_create_lod_group | UNVERIFIED | 3 | unsupported |  |
| 1642_ed_ungroup_lod_group | UNVERIFIED | 4 | unsupported |  |
| 1643_mo_evaluate_expressions | UNVERIFIED | 16 | unsupported |  |
| 1644_ct_merge_character_sets | PASS | 0 | adapter |  |
| 1645_cv_bezier_preset_bezier_corner | FAIL | 1 |  |  |
| 1646_cv_bezier_break_tangents | FAIL | 2 |  |  |
| 1647_cv_bezier_uneven_tangents | FAIL | 2 |  |  |
| 1648_cr_three_point_arc | FAIL | 6 | unsupported |  |
| 1649_cr_two_point_arc | FAIL | 5 | unsupported |  |
| 1650_sf_extend | FAIL | 4 | unsupported |  |
| 1651_sf_offset | FAIL | 5 | unsupported |  |
| 1652_sf_bevel | FAIL | 5 | unsupported |  |
| 1653_sf_intersect | FAIL | 7 | unsupported |  |
| 1654_sf_project_curve | FAIL | 6 | unsupported |  |
| 1655_sf_untrim | FAIL | 6 | unsupported |  |
| 1656_sf_circular_fillet | FAIL | 6 | unsupported |  |
| 1657_sf_freeform_fillet | FAIL | 5 | unsupported |  |
| 1658_sf_align | FAIL | 12 | unsupported |  |
| 1659_sf_global_stitch | FAIL | 6 | unsupported |  |
| 1660_sf_stitch_surface_points | FAIL | 5 | unsupported |  |
| 1661_cv_offset_on_surface | FAIL | 7 | unsupported |  |
| 1662_cv_extend_on_surface | FAIL | 7 | unsupported |  |
| 1663_cv_project_tangent | FAIL | 4 | unsupported |  |
| 1664_em_project_curve_on_mesh | PASS | 0 |  |  |
| 1665_em_split_with_projected_curve | FAIL | 2 | unsupported |  |
| 1666_sk_set_max_influences | FAIL | 4 | unsupported |  |
| 1667_sk_move_skinned_joints | FAIL | 23 | unsupported |  |
| 1668_cn_flow_path_object | FAIL | 21 | unsupported |  |
| 1669_cn_uv_pin | UNVERIFIED | 3 | unsupported |  |
| 1670_sh_set_combination_target | FAIL | 1 |  |  |
| 1672_tx_enable_disable | FAIL | 3 | unsupported |  |
| 1673_tx_create_blend | FAIL | 4 | unsupported |  |
| 1674_tx_remove_empty_tracks | FAIL | 2 | unsupported |  |
| 1675_ge_rot_interp_sync_euler | FAIL | 8 |  |  |
| 1676_ge_rot_interp_quat_tangent | FAIL | 5 |  |  |
| 1677_li_select_illuminated | UNVERIFIED | 2 | unsupported |  |
| 1678_li_make_shadow_links | FAIL | 1 |  |  |
| 1679_li_select_shadowed | UNVERIFIED | 2 | unsupported |  |
| 1682_fi_optimize_scene | PASS | 0 |  |  |
| 1683_tx_create_texture_reference | FAIL | 6 | unsupported |  |
| 1685_mo_displacement_to_polygons | FAIL | 5 |  |  |
| 1686_fd_air | FAIL | 6 | unsupported |  |
| 1687_fd_drag | FAIL | 6 | unsupported |  |
| 1688_fd_gravity | FAIL | 6 | unsupported |  |
| 1689_fd_newton | FAIL | 6 | unsupported |  |
| 1690_fd_radial | FAIL | 6 | unsupported |  |
| 1691_fd_turbulence | FAIL | 6 | unsupported |  |
| 1692_fd_uniform | FAIL | 6 | unsupported |  |
| 1693_fd_vortex | FAIL | 6 | unsupported |  |
| 1694_fd_air_on_object | FAIL | 5 | unsupported |  |
| 1695_fd_active_rigid_body | FAIL | 4 | unsupported |  |
| 1696_fd_passive_rigid_body | FAIL | 3 | unsupported |  |
| 1697_fd_pin_constraint | FAIL | 5 | unsupported |  |
| 1698_fd_hinge_constraint | FAIL | 5 | unsupported |  |
| 1699_fd_spring_constraint | FAIL | 5 | unsupported |  |
| 1700_fd_set_active_key | FAIL | 4 | unsupported |  |
| 1701_fd_set_passive_key | FAIL | 4 | unsupported |  |
| 1702_fd_break_rigid_connections | FAIL | 2 | unsupported |  |
| 1703_pb_range_start_end | UNVERIFIED | 2 | unsupported |  |
| 1704_df_curve_warp | UNVERIFIED | 3 | unsupported |  |
| 1705_df_morph | FAIL | 8 | unsupported |  |
| 1708_dp_polygon_reset_display | UNVERIFIED | 2 | unsupported |  |
| 1709_ky_add_time_warp | FAIL | 4 | unsupported |  |
| 1710_ky_delete_time_warp | FAIL | 3 | unsupported |  |
| 1711_se_all_particles | FAIL | 4 | unsupported |  |
| 1712_se_all_nparticles | FAIL | 4 | unsupported |  |
| 1713_se_all_ncloths | FAIL | 6 | unsupported |  |
| 1714_se_all_nrigids | FAIL | 6 | unsupported |  |
| 1715_se_all_rigid_bodies | FAIL | 2 | unsupported |  |
| 1716_ed_delete_all_particles | FAIL | 4 | unsupported |  |
| 1717_ed_delete_all_nparticles | FAIL | 5 | unsupported |  |
| 1718_ed_delete_all_ncloths | FAIL | 5 | unsupported |  |
| 1719_ed_delete_all_nrigids | FAIL | 7 | unsupported |  |
| 1720_ed_delete_all_rigid_bodies | FAIL | 3 | unsupported |  |
| 1721_ed_delete_rigid_bodies | FAIL | 3 | unsupported |  |
| 1722_fd_rigid_interpenetration | UNVERIFIED | 3 | unsupported |  |
| 1723_fd_create_rigid_solver | FAIL | 2 | unsupported |  |
| 1724_np_make_collide | FAIL | 5 | unsupported |  |
| 1725_np_soft_body | FAIL | 5 | unsupported |  |
| 1726_np_emit_from_object | FAIL | 5 | unsupported |  |
| 1727_np_instancer | FAIL | 5 | unsupported |  |
| 1728_np_fill_object | FAIL | 4 | unsupported |  |
| 1729_fx_fire | FAIL | 5 | unsupported |  |

## Details

### 1600_dp_hide_geometry: UNVERIFIED

Display > Hide > Hide Geometry > All (HideGeometry: hideShow) hides the geometry of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': False, 'bndHandle': True, 'box': False, 'camera1': True, 'cluHandle': True, 'crv': False, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': False, 'srf': False, 'tube': False}
- ball visibility: Maya True, ours False
- box visibility: Maya True, ours False
- crv visibility: Maya True, ours False
- plain visibility: Maya True, ours False
- srf visibility: Maya True, ours False
- tube visibility: Maya True, ours False

- note: mel:HideGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > All menu operator (runtime command HideGeometry)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1601_dp_hide_nurbssurfaces: UNVERIFIED

Display > Hide > Hide Geometry > NURBS Surfaces (HideNURBSSurfaces: hideShow) hides the NURBS surfaces of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': False, 'tube': True}
- srf visibility: Maya True, ours False

- note: mel:HideNURBSSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > NURBS Surfaces menu operator (runtime command HideNURBSSurfaces)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1602_dp_hide_nurbscurves: UNVERIFIED

Display > Hide > Hide Geometry > NURBS Curves (HideNURBSCurves: hideShow) hides the NURBS curves of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': False, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- crv visibility: Maya True, ours False

- note: mel:HideNURBSCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > NURBS Curves menu operator (runtime command HideNURBSCurves)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1603_dp_hide_polygonsurfaces: UNVERIFIED

Display > Hide > Hide Geometry > Polygon Surfaces (HidePolygonSurfaces: hideShow) hides the polygon surfaces of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': False, 'bndHandle': True, 'box': False, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': False, 'srf': True, 'tube': False}
- ball visibility: Maya True, ours False
- box visibility: Maya True, ours False
- plain visibility: Maya True, ours False
- tube visibility: Maya True, ours False

- note: mel:HidePolygonSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > Polygon Surfaces menu operator (runtime command HidePolygonSurfaces)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1604_dp_hide_deforminggeometry: UNVERIFIED

Display > Hide > Hide Geometry > Deforming Geometry (HideDeformingGeometry: hideShow) hides the deforming geometry of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': False, 'bndHandle': True, 'box': False, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': False}
- ball visibility: Maya True, ours False
- box visibility: Maya True, ours False
- tube visibility: Maya True, ours False

- note: mel:HideDeformingGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Geometry > Deforming Geometry menu operator (runtime command HideDeformingGeometry)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1605_dp_hide_kinematics: UNVERIFIED

Display > Hide > Hide Kinematics > All (HideKinematics: hideShow) hides the kinematics of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': False, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- ikh visibility: Maya True, ours False

- note: mel:HideKinematics is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Kinematics > All menu operator (runtime command HideKinematics)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1606_dp_hide_joints: UNVERIFIED

Display > Hide > Hide Kinematics > Joints (HideJoints: hideShow) hides the joints of a mixed scene.


- note: mel:HideJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Kinematics > Joints menu operator (runtime command HideJoints)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1607_dp_hide_ikhandles: UNVERIFIED

Display > Hide > Hide Kinematics > IK Handles (HideIKHandles: hideShow) hides the IK handles of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': False, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- ikh visibility: Maya True, ours False

- note: mel:HideIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Kinematics > IK Handles menu operator (runtime command HideIKHandles)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1608_dp_hide_deformers: UNVERIFIED

Display > Hide > Hide Deformers > All (HideDeformers: hideShow) hides the deformers of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': False, 'box': True, 'camera1': True, 'cluHandle': False, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': False, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- bndHandle visibility: Maya True, ours False
- cluHandle visibility: Maya True, ours False
- latLattice visibility: Maya True, ours False

- note: mel:HideDeformers is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > All menu operator (runtime command HideDeformers)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1609_dp_hide_lattices: UNVERIFIED

Display > Hide > Hide Deformers > Lattices (HideLattices: hideShow) hides the lattices of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': False, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- latLattice visibility: Maya True, ours False

- note: mel:HideLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > Lattices menu operator (runtime command HideLattices)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1610_dp_hide_clusters: UNVERIFIED

Display > Hide > Hide Deformers > Clusters (HideClusters: hideShow) hides the clusters of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': False, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- cluHandle visibility: Maya True, ours False

- note: mel:HideClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > Clusters menu operator (runtime command HideClusters)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1611_dp_hide_nonlinears: UNVERIFIED

Display > Hide > Hide Deformers > Nonlinears (HideNonlinears: hideShow) hides the nonlinears of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': False, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- bndHandle visibility: Maya True, ours False

- note: mel:HideNonlinears is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Deformers > Nonlinears menu operator (runtime command HideNonlinears)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1612_dp_hide_lights: UNVERIFIED

Display > Hide > Lights (HideLights: hideShow) hides the lights of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': False, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- lamp visibility: Maya True, ours False

- note: mel:HideLights is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Lights menu operator (runtime command HideLights)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1613_dp_hide_cameras: UNVERIFIED

Display > Hide > Cameras (HideCameras: hideShow) hides the cameras of a mixed scene.

- query out_vis: Maya {'ball': True, 'bndHandle': True, 'box': True, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': True, 'camera1': False, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- camera1 visibility: Maya True, ours False

- note: mel:HideCameras is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Cameras menu operator (runtime command HideCameras)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1614_dp_show_geometry: UNVERIFIED

Display > Show > Show Geometry > All (ShowGeometry: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': True, 'bndHandle': False, 'box': True, 'camera1': False, 'cluHandle': False, 'crv': True, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': True, 'srf': True, 'tube': True}
- ball visibility: Maya False, ours True
- box visibility: Maya False, ours True
- crv visibility: Maya False, ours True
- plain visibility: Maya False, ours True
- srf visibility: Maya False, ours True
- tube visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > All menu operator (runtime command ShowGeometry)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1615_dp_show_nurbssurfaces: UNVERIFIED

Display > Show > Show Geometry > NURBS Surfaces (ShowNURBSSurfaces: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': True, 'tube': False}
- srf visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowNURBSSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > NURBS Surfaces menu operator (runtime command ShowNURBSSurfaces)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1616_dp_show_nurbscurves: UNVERIFIED

Display > Show > Show Geometry > NURBS Curves (ShowNURBSCurves: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': True, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- crv visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowNURBSCurves is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > NURBS Curves menu operator (runtime command ShowNURBSCurves)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1617_dp_show_polygonsurfaces: UNVERIFIED

Display > Show > Show Geometry > Polygon Surfaces (ShowPolygonSurfaces: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': True, 'bndHandle': False, 'box': True, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': True, 'srf': False, 'tube': True}
- ball visibility: Maya False, ours True
- box visibility: Maya False, ours True
- plain visibility: Maya False, ours True
- tube visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowPolygonSurfaces is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > Polygon Surfaces menu operator (runtime command ShowPolygonSurfaces)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1618_dp_show_deforminggeometry: UNVERIFIED

Display > Show > Show Geometry > Deforming Geometry (ShowDeformingGeometry: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': True, 'bndHandle': False, 'box': True, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': True}
- ball visibility: Maya False, ours True
- box visibility: Maya False, ours True
- tube visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowDeformingGeometry is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Geometry > Deforming Geometry menu operator (runtime command ShowDeformingGeometry)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1619_dp_show_kinematics: UNVERIFIED

Display > Show > Show Kinematics > All (ShowKinematics: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': True, 'ikh': True, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- effector1 visibility: Maya False, ours True
- ikh visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowKinematics is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Kinematics > All menu operator (runtime command ShowKinematics)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1620_dp_show_joints: UNVERIFIED

Display > Show > Show Kinematics > Joints (ShowJoints: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': True, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- effector1 visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowJoints is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Kinematics > Joints menu operator (runtime command ShowJoints)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1621_dp_show_ikhandles: UNVERIFIED

Display > Show > Show Kinematics > IK Handles (ShowIKHandles: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': True, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- ikh visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowIKHandles is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Kinematics > IK Handles menu operator (runtime command ShowIKHandles)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1622_dp_show_deformers: UNVERIFIED

Display > Show > Show Deformers > All (ShowDeformers: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': True, 'box': False, 'camera1': False, 'cluHandle': True, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': True, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- bndHandle visibility: Maya False, ours True
- cluHandle visibility: Maya False, ours True
- latLattice visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowDeformers is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > All menu operator (runtime command ShowDeformers)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1623_dp_show_lattices: UNVERIFIED

Display > Show > Show Deformers > Lattices (ShowLattices: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': True, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- latLattice visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowLattices is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > Lattices menu operator (runtime command ShowLattices)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1624_dp_show_clusters: UNVERIFIED

Display > Show > Show Deformers > Clusters (ShowClusters: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': True, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- cluHandle visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowClusters is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > Clusters menu operator (runtime command ShowClusters)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1625_dp_show_nonlinears: UNVERIFIED

Display > Show > Show Deformers > Nonlinears (ShowNonlinears: hideShow) after Display > Hide > All.

- query out_vis: Maya {'ball': False, 'bndHandle': False, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}, ours {'ball': False, 'bndHandle': True, 'box': False, 'camera1': False, 'cluHandle': False, 'crv': False, 'effector1': False, 'ikh': False, 'ja': False, 'jb': False, 'jc': False, 'lamp': False, 'latBase': False, 'latLattice': False, 'loc': False, 'plain': False, 'srf': False, 'tube': False}
- bndHandle visibility: Maya False, ours True

- note: mel:HideAll is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > All menu operator (runtime command HideAll)
- note: mel:ShowNonlinears is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Deformers > Nonlinears menu operator (runtime command ShowNonlinears)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1626_dp_show_last_hidden: UNVERIFIED

Display > Show > Show Last Hidden (showLastHidden) after hiding the box and then the ball.

- query out_vis: Maya {'ball': False, 'bndHandle': True, 'box': False, 'camera1': True, 'cluHandle': True, 'crv': False, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}, ours {'ball': True, 'bndHandle': True, 'box': False, 'camera1': True, 'cluHandle': True, 'crv': True, 'effector1': False, 'ikh': True, 'ja': True, 'jb': True, 'jc': True, 'lamp': True, 'latBase': True, 'latLattice': True, 'loc': True, 'plain': True, 'srf': True, 'tube': True}
- ball visibility: Maya False, ours True
- crv visibility: Maya False, ours True
- selection: Maya [], ours ['ball', 'crv']

- note: mel:HideSelectedObjects is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Hide > Hide Selection menu operator (runtime command HideSelectedObjects)
- note: mel:ShowLastHidden is not in the kit's cmds shim: run through the harness stand-in the kit's Display > Show > Show Last Hidden menu operator (runtime command ShowLastHidden)
- note: unverified: hideShow / showLastHidden is a no-op in headless mayapy: record in GUI Maya (gui_record.py)

### 1627_dp_joint_labels: PASS

Display > Animation > Joint Labels (ToggleJointLabels: displayJointLabels 2) on two selected joints.


### 1629_df_blend_shape_add: FAIL

Deform > Blend Shape > Add (blendShape -e -t, menu defaults) a second target, weight 1.

- selection: Maya ['t1'], ours ['t2', 'base']

### 1630_df_blend_shape_remove: FAIL

Deform > Blend Shape > Remove (blendShape -e -rm) the second of two targets.

- selection: Maya ['t1'], ours ['t2', 'base']

### 1631_df_reset_lattice: PASS

Deform > Lattice > Reset Lattice (lattice -e -latticeReset) after moving the top lattice points.


### 1632_df_remove_lattice_tweaks: PASS

Deform > Lattice > Remove Lattice Tweaks (lattice -e -removeTweaks) after moving the top lattice points.


### 1633_df_wire_add: FAIL

Deform > Wire > Add (AddWire: performWireAdd) a second wire curve to a wire deformer, both moved up.

- unsupported: mel AddWire
- query out_pt: Maya ((0, 0.75, 0), (0, 2.22e-16, -1), (0, 0.5625, 2)), ours not reached
- query out_wires: Maya ('curveShape1', 'curveShape2'), ours not reached
- transforms missing in ours: c2BaseWire
- c1BaseWire shape: Maya 'c1BaseWireurveShape', ours 'curveShape1'
- pShape: 42 of 81 vertices differ (max 0.75 cm)
-   vertex 13: Maya (0, 0.75, 1.5), ours (0, -1.132e-07, 1.5)
-   vertex 40: Maya (0, 0.75, 0), ours (0, 0, 0)
-   vertex 12: Maya (-0.5, 0.7042, 1.5), ours (-0.5, -1.132e-07, 1.5)
-   vertex 14: Maya (0.5, 0.7042, 1.5), ours (0.5, -1.132e-07, 1.5)
-   vertex 39: Maya (-0.5, 0.7042, 0), ours (-0.5, 0, 0)
-   vertex 41: Maya (0.5, 0.7042, 0), ours (0.5, 0, 0)
-   vertex 11: Maya (-1, 0.566, 1.5), ours (-1, -1.132e-07, 1.5)
-   vertex 15: Maya (1, 0.566, 1.5), ours (1, -1.132e-07, 1.5)
-   ... 34 more

### 1634_df_wire_remove: FAIL

Deform > Wire > Remove (RemoveWire: performWireRemove) the second of two wire curves.

- unsupported: wire: Invalid flag 'e'
- query out_pt: Maya ((0, 0, 0), (0, 2.22e-16, -1), (0, -4.441e-16, 2)), ours not reached
- query out_wires: Maya ('curveShape1'), ours not reached
- c1BaseWire shape: Maya 'c1BaseWireurveShape', ours 'curveShape1'
- selection: Maya ['c2'], ours ['c1']

### 1635_df_wire_reset: FAIL

Deform > Wire > Reset (ResetWire: performWireReset) after moving the wire curve's CVs.

- unsupported: mel ResetWire
- query out_pt: Maya ((0, 0, 0), (0, 2.22e-16, -1), (0, -4.441e-16, 2)), ours not reached
- c1BaseWire shape: Maya 'c1BaseWireurveShape', ours 'curveShape1'
- pShape: 21 of 81 vertices differ (max 0.75 cm)
-   vertex 40: Maya (0, 0, 0), ours (0, 0.75, 5.662e-08)
-   vertex 39: Maya (-0.5, 0, 0), ours (-0.5, 0.7041, 5.316e-08)
-   vertex 41: Maya (0.5, 0, 0), ours (0.5, 0.7041, 5.316e-08)
-   vertex 38: Maya (-1, 0, 0), ours (-1, 0.5659, 4.272e-08)
-   vertex 42: Maya (1, 0, 0), ours (1, 0.5659, 4.272e-08)
-   vertex 49: Maya (0, 1.11e-16, -0.5), ours (0, 0.5625, -0.5)
-   vertex 31: Maya (0, -1.11e-16, 0.5), ours (0, 0.5625, 0.5)
-   vertex 48: Maya (-0.5, 1.11e-16, -0.5), ours (-0.5, 0.5281, -0.5)
-   ... 13 more

### 1636_df_wire_dropoff_locator: FAIL

Deform > Wire > Wire Dropoff Locator (WireDropoffLocator) at the wire curve's middle point, envelope 0.

- error in ours: RuntimeError: Components are not supported: c1.u[0.5]
- query out_kids: Maya ('curveShape1'), ours not reached
- query out_locs: Maya ('curveShape1->locatorShape1'), ours not reached
- transforms missing in ours: locator1
- c1BaseWire shape: Maya 'c1BaseWireurveShape', ours 'curveShape1'
- pShape history: Maya wire1, polyPlane1, curveShape1->locatorShape1, ours wire1, polyPlane1
- selection: Maya ['locator1'], ours ['c1']

### 1637_df_wrap_add_influence: FAIL

Deform > Wrap > Add Influence (AddWrapInfluence) a second wrap driver, then both drivers moved.

- unsupported: mel AddWrapInfluence
- query out_pt: Maya ((-1, -2.22e-16, 1), (-0.5, -1.11e-16, 0.5), (-2.22e-16, 0, 0), (1, 2.22e-16, -1)), ours not reached
- transforms missing in ours: driver2Base
- mesh driver2BaseShape missing in ours
- driver2Shape: 1 of 4 vertices differ (max 1 cm)
-   vertex 0: Maya (-0.5, 1.1, 0.5), ours (-0.5, 0.1, 0.5)
- drivenShape history: Maya wrap1, polyPlane1, polyPlane2, polyPlane3, ours wrap1, polyPlane1, polyPlane2
- selection: Maya ['driven'], ours ['driven', 'driver2']

- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 1638_df_wrap_remove_influence: FAIL

Deform > Wrap > Remove Influence (RemoveWrapInfluence) of the second wrap driver.

- unsupported: mel AddWrapInfluence
- query out_pt: Maya ((-1, -2.22e-16, 1), (-0.5, -1.11e-16, 0.5), (-2.22e-16, 0, 0), (1, 2.22e-16, -1)), ours not reached
- driver2Shape: 1 of 4 vertices differ (max 1 cm)
-   vertex 0: Maya (-0.5, 1.1, 0.5), ours (-0.5, 0.1, 0.5)
- selection: Maya ['driven'], ours ['driven', 'driver2']

- note: mel:CreateWrap is not in the kit's cmds shim: run through the harness stand-in allset.deformer WRAP (Deform > Wrap)

### 1640_df_pose_interpolator: UNVERIFIED

Deform > Pose Space Deformation > Create Pose Interpolator (CreatePoseInterpolator) on a selected joint.

- unsupported: mel CreatePoseInterpolator
- query out_nodes: Maya (), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1641_ed_create_lod_group: UNVERIFIED

Edit > LOD (Level of Detail) > Create LOD Group (LevelOfDetailGroup) of three selected cubes.

- unsupported: mel LevelOfDetailGroup
- query out_groups: Maya (), ours not reached
- query out_parent: Maya (None, None, None), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1642_ed_ungroup_lod_group: UNVERIFIED

Edit > LOD (Level of Detail) > Ungroup LOD Group (LevelOfDetailUngroup) after Create LOD Group.

- unsupported: mel LevelOfDetailGroup
- query out_groups: Maya (), ours not reached
- query out_parent: Maya (None, None, None), ours not reached
- selection: Maya [], ours ['lod0', 'lod1', 'lod2']

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1643_mo_evaluate_expressions: UNVERIFIED

Modify > Evaluate Nodes > Expressions off (DisableExpressions): time changes leave the expression's channel; restored after.

- unsupported: mel DisableExpressions
- query out_off: Maya 5, ours not reached
- query out_on: Maya 6, ours not reached
- box translateY: Maya 6, ours 1
- box rotate_pivot_wsY: Maya 6, ours 1
- box world position: Maya (0, 6, 0), ours (0, 1, 7.55e-08)
- boxShape: 8 of 8 vertices differ (max 5 cm)
-   vertex 0: Maya (-0.5, 5.5, 0.5), ours (-0.5, 0.5, 0.5)
-   vertex 1: Maya (0.5, 5.5, 0.5), ours (0.5, 0.5, 0.5)
-   vertex 4: Maya (-0.5, 6.5, -0.5), ours (-0.5, 1.5, -0.5)
-   vertex 5: Maya (0.5, 6.5, -0.5), ours (0.5, 1.5, -0.5)
-   vertex 2: Maya (-0.5, 6.5, 0.5), ours (-0.5, 1.5, 0.5)
-   vertex 3: Maya (0.5, 6.5, 0.5), ours (0.5, 1.5, 0.5)
-   vertex 6: Maya (-0.5, 5.5, -0.5), ours (-0.5, 0.5, -0.5)
-   vertex 7: Maya (0.5, 5.5, -0.5), ours (0.5, 0.5, -0.5)
- current time: Maya 12.0, ours 2.0

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1644_ct_merge_character_sets: PASS

Control > Merge Character Sets (MergeCharacterSet) of three character sets on one cube.


- note: mel:MergeCharacterSet is not in the kit's cmds shim: run through the harness stand-in the kit's Key > Merge Character Sets menu operator (runtime command MergeCharacterSet)

### 1645_cv_bezier_preset_bezier_corner: FAIL

Curves > Bezier Curves > Anchor Presets > Bezier Corner (bezierAnchorPreset -preset 1) on a Bezier anchor.

- query out_cvs: Maya ((0, 0, 0), (1, 2, 0), (2, 1, 0), (3, 0, 0), (4, -1, 0), (5, -2, 0), (6, 0, 0)), ours ((0, 0, -0), (1, 2, -0), (2, 2, -0), (3, 0, -0), (4, -2, -0), (5, -2, -0), (6, 0, -0))

### 1646_cv_bezier_break_tangents: FAIL

Curves > Bezier Curves > Tangent Options > Break Anchor Tangents (bezierAnchorState -smooth 0), then one tangent moved.

- error in ours: RuntimeError: bz.cv[4] does not exist
- query out_cvs: Maya ((0, 0, 0), (1, 2, 0), (2, 1, 0), (3, 0, 0), (4, -1, 0), (5, -2, 0), (6, 0, 0)), ours not reached

### 1647_cv_bezier_uneven_tangents: FAIL

Curves > Bezier Curves > Tangent Options > Uneven Anchor Tangents (bezierAnchorState -even 0), then one tangent moved.

- error in ours: RuntimeError: bz.cv[4] does not exist
- query out_cvs: Maya ((0, 0, 0), (1, 2, 0), (1.4174, 1.5826, 0), (3, 0, 0), (5, -2, 0), (5, -2, 0), (6, 0, 0)), ours not reached

### 1648_cr_three_point_arc: FAIL

Create > Curve Tools > Three Point Circular Arc (the tool's makeThreePointCircularArc node) through three points.

- unsupported: createNode
- query out_len: Maya 6.2829, ours not reached
- query out_r: Maya 2, ours not reached
- transforms missing in ours: arc
- NURBS arcShape (arc) missing in ours
- selection: Maya ['arc'], ours []

### 1649_cr_two_point_arc: FAIL

Create > Curve Tools > Two Point Circular Arc (the tool's makeTwoPointCircularArc node) between two points, radius 3.

- unsupported: createNode
- query out_len: Maya 4.3784, ours not reached
- transforms missing in ours: arc
- NURBS arcShape (arc) missing in ours
- selection: Maya ['arc'], ours []

### 1650_sf_extend: FAIL

Surfaces > Extend (extendSurface, distance 1, both sides of U) of a NURBS plane.

- unsupported: extendSurface
- query out_n: Maya ('srfA', 'extendSurface1'), ours not reached
- srfAShape spans: Maya (2, 5), ours (2, 2)
- srfAShape cv_counts: Maya (5, 8), ours (5, 5)

### 1651_sf_offset: FAIL

Surfaces > Offset (offsetSurface -distance 1) of a NURBS sphere.

- unsupported: offsetSurface
- query out_n: Maya ('surface1', 'offsetSurface1'), ours not reached
- transforms missing in ours: surface1
- NURBS offsetNurbsSurface1 (surface1) missing in ours
- selection: Maya ['surface1'], ours ['ball']

### 1652_sf_bevel: FAIL

Surfaces > Bevel (bevel, defaults) of a NURBS circle.

- unsupported: bevel
- query out_n: Maya ('beveledSurface1', 'bevel1'), ours not reached
- transforms missing in ours: beveledSurface1
- NURBS beveledSurfaceShape1 (beveledSurface1) missing in ours
- selection: Maya ['beveledSurface1'], ours ['ring']

### 1653_sf_intersect: FAIL

Surfaces > Intersect (intersect) of a NURBS plane and sphere: curves on both surfaces.

- unsupported: intersect
- query out_crv: Maya ('srfAShape->intersectionCurve1_Shape1', 'srfAShape->intersectionCurve1_Shape2'), ours not reached
- query out_n: Maya ('srfA->intersectionCurve1', 'intersectSurface1'), ours not reached
- transforms missing in ours: intersectionCurve1, intersectionCurve1_1, intersectionCurve1_2
- NURBS intersectionCurve1_Shape1 (intersectionCurve1_1) missing in ours
- NURBS intersectionCurve1_Shape2 (intersectionCurve1_2) missing in ours
- selection: Maya ['intersectionCurve1'], ours ['ball']

### 1654_sf_project_curve: FAIL

Surfaces > Project Curve on Surface (projectCurve, view direction off: surface normal) of a circle onto a plane.

- unsupported: projectCurve
- query out_crv: Maya ('ringShape', 'srfAShape->projectionCurve1_Shape1'), ours not reached
- query out_n: Maya ('srfA->projectionCurve1', 'projectCurve1'), ours not reached
- transforms missing in ours: projectionCurve1, projectionCurve1_1
- NURBS projectionCurve1_Shape1 (projectionCurve1_1) missing in ours
- selection: Maya ['projectionCurve1'], ours ['ring']

### 1655_sf_untrim: FAIL

Surfaces > Untrim (untrim) of a plane trimmed by a projected circle.

- unsupported: projectCurve
- query out_n: Maya ('srfA', 'untrim1'), ours not reached
- transforms missing in ours: projectionCurve1, projectionCurve1_1
- srfA shape: Maya 'srfAtrimmedSurfaceShape1', ours 'srfAShape'
- NURBS projectionCurve1_Shape1 (projectionCurve1_1) missing in ours
- selection: Maya ['projectionCurve1'], ours ['ring']

- note: Maya names the NURBS shape srfAtrimmedSurfaceShape1, ours srfAShape

### 1656_sf_circular_fillet: FAIL

Surfaces > Surface Fillet > Circular Fillet (circularFillet, radii 0.5) between two perpendicular planes.

- unsupported: circularFillet
- query out_n: Maya ('circularFilletSurface1', 'rbfSrf1'), ours not reached
- transforms missing in ours: circularFilletSurface1, circularFilletSurface1_1
- NURBS circularFilletSurface1_Shape1 (circularFilletSurface1_1) missing in ours
- srfBShape: same CVs, different CV order (24 of 25)
- selection: Maya ['circularFilletSurface1'], ours ['srfB']

### 1657_sf_freeform_fillet: FAIL

Surfaces > Surface Fillet > Freeform Fillet (freeFormFillet) between isoparms of two planes.

- unsupported: freeFormFillet
- query out_n: Maya ('freeformFilletSurface1', 'ffFilletSrf1'), ours not reached
- transforms missing in ours: freeformFilletSurface1
- NURBS freeformFilletSurfaceShape1 (freeformFilletSurface1) missing in ours
- selection: Maya ['freeformFilletSurface1'], ours ['srfB']

### 1658_sf_align: FAIL

Surfaces > Align (alignSurface, position continuity) of two planes' facing edges.

- unsupported: alignSurface
- query out_n: Maya ('srfA', 'srfB', 'alignSurface1'), ours not reached
- srfAShape: 25 of 25 CVs differ (max 1.414 cm)
-   cv 20: Maya (3, 1, 2), ours (2, -1.51e-07, 2)
-   cv 5: Maya (-0.3333, 1, 2), ours (-1.3333, -1.51e-07, 2)
-   cv 10: Maya (1, 1, 2), ours (0, -1.51e-07, 2)
-   cv 21: Maya (3, 1, 1.3333), ours (2, -1.007e-07, 1.3333)
-   cv 15: Maya (2.3333, 1, 2), ours (1.3333, -1.51e-07, 2)
-   cv 6: Maya (-0.3333, 1, 1.3333), ours (-1.3333, -1.007e-07, 1.3333)
-   cv 0: Maya (-1, 1, 2), ours (-2, -1.51e-07, 2)
-   cv 11: Maya (1, 1, 1.3333), ours (0, -1.007e-07, 1.3333)
-   ... 17 more

### 1659_sf_global_stitch: FAIL

Surfaces > Stitch > Global Stitch (globalStitch) of two planes with a small gap.

- unsupported: globalStitch
- query out_n: Maya ('srfAglobalStitchedSurface1', 'srfBglobalStitchedSurface1', 'globalStitch1'), ours not reached
- transforms missing in ours: srfAglobalStitchedSurface1, srfBglobalStitchedSurface1
- NURBS srfAglobalStitchedSurfaceShape1 (srfAglobalStitchedSurface1) missing in ours
- NURBS srfBglobalStitchedSurfaceShape1 (srfBglobalStitchedSurface1) missing in ours
- selection: Maya ['srfAglobalStitchedSurface1', 'srfBglobalStitchedSurface1'], ours ['srfB']

### 1660_sf_stitch_surface_points: FAIL

Surfaces > Stitch > Stitch Surface Points (stitchSurfacePoints) of two corner CVs of two planes.

- unsupported: stitchSurfacePoints
- query out_n: Maya ('srfAShapestitchedSurface1', 'srfBShapestitchedSurface1', 'avgNurbsSurfacePoints1', 'stitchSrf2', 'stitchSrf3'), ours not reached
- transforms only in ours: srfA, srfB
- selection: Maya None, ours ['srfB']
- current time: Maya None, ours 1.0

### 1661_cv_offset_on_surface: FAIL

Curves > Offset > Offset Curve On Surface (offsetCurveOnSurface -distance 0.3) of a curve on a plane.

- unsupported: offsetCurveOnSurface
- query out_crv: Maya ('srfAShape->curveShape1', 'srfAShape->offsetNurbsCosShape1'), ours not reached
- query out_n: Maya ('srfA', 'offsetCos1'), ours not reached
- transforms missing in ours: offsetNurbsCos1
- curve1 parent: Maya 'srfAShape', ours 'srfA'
- NURBS offsetNurbsCosShape1 (offsetNurbsCos1) missing in ours
- selection: Maya ['srfA'], ours ['curve1']

### 1662_cv_extend_on_surface: FAIL

Curves > Extend > Extend Curve On Surface (extendCurve on a curve on surface, distance 0.5).

- unsupported: extendCurve: Invalid flag 'cos'
- query out_crv: Maya ('srfAShape->curveShape1'), ours not reached
- query out_n: Maya ('srfA->curve1'), ours not reached
- curve1 parent: Maya 'srfAShape', ours 'srfA'
- curveShape1 spans: Maya (4), ours (1)
- curveShape1 cv_counts: Maya (7), ours (4)
- selection: Maya [], ours ['curve1']

### 1663_cv_project_tangent: FAIL

Curves > Project Tangent (projectTangent) of a curve's end to a NURBS plane's edge.

- unsupported: projectTangent
- query out_n: Maya ('ca', 'srfA', 'projectTangent1'), ours not reached
- curveShape1: 1 of 4 CVs differ (max 1 cm)
-   cv 2: Maya (-2, -4.33e-17, 0.7071), ours (-2.5, 0.5, 3.775e-08)

### 1664_em_project_curve_on_mesh: PASS

Edit Mesh > Project Curve on Mesh (polyProjectCurve, direction -Y) of a circle onto a plane.


### 1665_em_split_with_projected_curve: FAIL

Edit Mesh > Split Mesh with Projected Curve (polySplitCtx2 / SplitMeshWithProjectedCurve) along a projected circle.

- unsupported: mel SplitMeshWithProjectedCurve
- query out_counts: Maya {'vertex': 25, 'face': 16}, ours not reached

### 1666_sk_set_max_influences: FAIL

Skin > Edit Influences > Set Max Influences (performMaxInfluences, option-box defaults) on a 4-joint cylinder.

- unsupported: mel performMaxInfluences
- query out_mi: Maya 5, ours not reached
- query out_n: Maya (4, 4, 4), ours not reached
- query out_omi: Maya False, ours not reached

### 1667_sk_move_skinned_joints: FAIL

Skin > Move Skinned Joints (skinCluster -moveJointsMode): a joint moved while on leaves the mesh, then off.

- unsupported: skinCluster: Invalid flag 'moveJointsMode'
- query out_pt: Maya ((0.5646, 1.0479, -0.866), (-0.2005, 4.0494, -0.866), (-0.8959, 5.9299, -0.866)), ours not reached
- j2 rotateZ: Maya 20, ours 0
- j2 world matrix axes: Maya (0.9397, 0.342, 0, 0, -0.342, 0.9397, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- j3 translateX: Maya 1, ours 0
- j3 rotate_pivot_wsX: Maya 0.2557, ours 0; rotate_pivot_wsY: Maya 4.2214, ours 4
- j3 world matrix axes: Maya (0.9397, 0.342, 0, 0, -0.342, 0.9397, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- j3 world position: Maya (0.2557, 4.2214, 0), ours (0, 4, 3.02e-07)
- j3 joint world position: Maya (0.2557, 4.2214, 0), ours (0, 4, 3.02e-07)
- j4 rotate_pivot_wsX: Maya -0.4284, ours 0; rotate_pivot_wsY: Maya 6.1008, ours 6
- j4 world matrix axes: Maya (0.9397, 0.342, 0, 0, -0.342, 0.9397, 0, 0, 0, 0, 1), ours (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
- j4 world position: Maya (-0.4284, 6.1008, 0), ours (0, 6, 4.53e-07)
- j4 joint world position: Maya (-0.4284, 6.1008, 0), ours (0, 6, 4.53e-07)
- armShape: 42 of 42 vertices differ (max 1.43 cm)
-   vertex 41: Maya (-0.426, 6.1006, 0), ours (1, 6, 4.53e-07)
-   vertex 38: Maya (-2.3056, 5.4177, -1.49e-07), ours (-1, 6, 4.53e-07)
-   vertex 39: Maya (-1.8357, 5.5885, 0.866), ours (-0.5, 6, 0.866)
-   vertex 40: Maya (-0.8959, 5.9299, 0.866), ours (0.5, 6, 0.866)
-   vertex 37: Maya (-1.8357, 5.5885, -0.866), ours (-0.5, 6, -0.866)
-   vertex 36: Maya (-0.8959, 5.9299, -0.866), ours (0.5, 6, -0.866)
-   vertex 35: Maya (-0.0792, 5.16, 0), ours (1, 5, 3.775e-07)
-   vertex 32: Maya (-1.9594, 4.4805, -1.49e-07), ours (-1, 5, 3.775e-07)
-   ... 34 more

- note: armShape: skin weights not compared (vertices don't match)

### 1668_cn_flow_path_object: FAIL

Constrain > Motion Paths > Flow Path Object (FlowPathObject, defaults: lattice around the object) on a cube on a motion path.

- unsupported: mel FlowPathObject
- query out_lat: Maya ('ffd1LatticeShape'), ours not reached
- query out_pt: Maya ((6.4865, 0.5, 1.4937), (6.4486, -0.5, 3.4933)), ours not reached
- transforms missing in ours: ffd1Base, ffd1Lattice
- box translateX: Maya 6.9675, ours 0; translateZ: Maya 2.4991, ours 0
- box rotateY: Maya -89.7112, ours -45
- box rotate_pivot_wsX: Maya 6.9675, ours 0; rotate_pivot_wsZ: Maya 2.4991, ours -0
- box world matrix axes: Maya (-0.005, 5.551e-17, 1, 0, 1, -2.22e-16, 0.005, 0, 2.776e-16, 1, 0), ours (-0.7071, -2.899e-07, 0.7071, 0, 0.7071, 4.777e-08, 0.7071, 0, -9.299e-08, 1, 1.108e-07)
- box world position: Maya (6.9675, 0, 2.4991), ours (0, 0, 0)
- boxShape: 8 of 8 vertices differ (max 8.193 cm)
-   vertex 3: Maya (7.4676, 0.5, 3.5), ours (-0.3536, 0.5, 1.0607)
-   vertex 5: Maya (7.4676, -0.5, 3.5), ours (-0.3536, -0.5, 1.0607)
-   vertex 1: Maya (6.4486, 0.5, 3.4933), ours (-1.0607, 0.5, 0.3536)
-   vertex 7: Maya (6.4486, -0.5, 3.4933), ours (-1.0607, -0.5, 0.3536)
-   vertex 2: Maya (7.4677, 0.5, 1.5), ours (1.0607, 0.5, -0.3536)
-   vertex 4: Maya (7.4677, -0.5, 1.5), ours (1.0607, -0.5, -0.3536)
-   vertex 0: Maya (6.4865, 0.5, 1.4937), ours (0.3536, 0.5, -1.0607)
-   vertex 6: Maya (6.4865, -0.5, 1.4937), ours (0.3536, -0.5, -1.0607)
- boxShape history: Maya ffd1, polyCube1, flow1, motionPath1, motionPath1_uValue, ours polyCube1
- selection: Maya ['ffd1Lattice'], ours ['box']
- current time: Maya 12.0, ours 1.0

### 1669_cn_uv_pin: UNVERIFIED

Constrain > UV Pin (UVPin) on a selected face of a plane: a uvPin node and a pinned locator.

- unsupported: mel UVPin
- query out_locs: Maya (), ours not reached
- query out_pins: Maya (), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1670_sh_set_combination_target: FAIL

Shape Editor > Shapes > Set as Combination Target (combinationShape): target 3 driven by targets 1 and 2.

- baseShape history: Maya bs, polyCube1, combinationShape, ours bs, polyCube1

### 1672_tx_enable_disable: FAIL

Trax Editor > Modify > Enable/Disable (clipSchedule -clipIndex 0 -enable 0) of the only clip.

- unsupported: character: Invalid flag 'scheduler'
- query out_en: Maya False, ours not reached
- query out_x12: Maya 0, ours not reached

### 1673_tx_create_blend: FAIL

Trax Editor > Create > Blend (clipSchedule -blend) of two overlapping instances of one clip.

- unsupported: character: Invalid flag 'scheduler'
- query out_blends: Maya ('animBlendInOut1'), ours not reached
- query out_info: Maya ('clip1,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n', 'clip2,1,12.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n'), ours not reached
- query out_x15: Maya 6.7213, ours not reached

### 1674_tx_remove_empty_tracks: FAIL

Trax Editor > Modify > Remove Empty Tracks (clipSchedule -removeEmptyTracks) after a clip on track 3.

- unsupported: character: Invalid flag 'scheduler'
- query out_track: Maya 1, ours not reached

### 1675_ge_rot_interp_sync_euler: FAIL

Graph Editor > Curves > Change Rotation Interp > Synchronized Euler (rotationInterpolation -c euler) after quaternion slerp.

- query out_r18: Maya ((60, 90.3261, -7.759e-07)), ours ((-30, 56.413, 90))
- query out_r6: Maya ((38.8805, 12.9724, -5.198e-07)), ours ((38.8805, 16.2064, 0))
- box.rotateX key values: Maya (0, 90, 30), ours (0, 90, -150)
- box.rotateX in-between values differ on 12 frames (worst frame 24: Maya 30, ours -150)
- box.rotateY key values: Maya (0, 45, 120), ours (0, 45, 60)
- box.rotateY in-between values differ on 22 frames (worst frame 24: Maya 120, ours 60)
- box.rotateZ key values: Maya (0, -1.203e-06, -3.485e-07), ours (0, 2.614e-06, 180)
- box.rotateZ in-between values differ on 12 frames (worst frame 24: Maya -3.485e-07, ours 180)

- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1676_ge_rot_interp_quat_tangent: FAIL

Graph Editor > Curves > Change Rotation Interp > Quaternion Tangent Dependent (rotationInterpolation -c quaternion).

- query out_r18: Maya ((139.5053, 75.2923, 75.8658)), ours ((113.8818, 77.2066, 54.565))
- query out_r6: Maya ((38.8214, 13.6778, -10.7908)), ours ((37.3483, 19.931, -9.9374))
- box.rotateX in-between values differ on 21 frames (worst frame 20: Maya -174.6222, ours 171.0144)
- box.rotateY in-between values differ on 21 frames (worst frame 6: Maya 13.6778, ours 19.931)
- box.rotateZ in-between values differ on 21 frames (worst frame 19: Maya 107.0798, ours 84.9755)

- note: box.rotateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateY tangents: Maya auto/auto, ours auto_clamped/auto_clamped
- note: box.rotateZ tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1677_li_select_illuminated: UNVERIFIED

Lighting/Shading > Select Objects Illuminated by Light (SelectObjectsIlluminatedByLight) with lamp1 selected, ballB unlinked.

- unsupported: mel SelectObjectsIlluminatedByLight
- query out_sel: Maya ('lampShape1'), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1678_li_make_shadow_links: FAIL

Lighting/Shading > Make Shadow Links (lightlink -make -shadow) of lamp1 and ballB after breaking them.

- query out_sh: Maya ('ballB', 'ballBShape', 'boxA', 'boxAShape', 'initialParticleSE', 'initialShadingGroup'), ours ('ballB', 'ballBShape', 'boxA', 'boxAShape')

### 1679_li_select_shadowed: UNVERIFIED

Lighting/Shading > Select Objects Shadowed by Light (SelectObjectsShadowedByLight) with lamp1 selected, ballB's shadow link broken.

- unsupported: mel SelectObjectsShadowedByLight
- query out_sel: Maya ('lampShape1'), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1682_fi_optimize_scene: PASS

File > Optimize Scene Size (OptimizeScene: cleanUpScene 1, defaults) with empty groups and an unused material.


### 1683_tx_create_texture_reference: FAIL

Texturing > Create Texture Reference Object (CreateTextureReferenceObject) of a selected sphere.

- unsupported: mel CreateTextureReferenceObject
- query out_ref: Maya ('ball_reference'), ours not reached
- query out_t: Maya ('ball', 'ball_reference'), ours not reached
- transforms missing in ours: ball_reference
- mesh ballShape_reference missing in ours
- selection: Maya ['ball_reference'], ours ['ball']

### 1685_mo_displacement_to_polygons: FAIL

Modify > Convert > Displacement to Polygons (DisplacementToPolygon) of a plane with a checker displacement.

- error in ours: RuntimeError: shadingNode: Maya Workflow Kit can't make a 'displacementShader' node
- query out_t: Maya ('p', 'p_displacement1'), ours not reached
- transforms missing in ours: p_displacement1
- mesh pShape_displacement1 missing in ours
- selection: Maya ['p_displacement1'], ours ['chk']

### 1686_fd_air: FAIL

Fields/Solvers > Air (Air runtime command, defaults) with nothing selected: a airField at the origin.

- unsupported: mel Air
- query out_att: Maya 1, ours not reached
- query out_f: Maya ('airField1'), ours not reached
- query out_mag: Maya 4, ours not reached
- transforms missing in ours: airField1
- selection: Maya ['airField1'], ours []

### 1687_fd_drag: FAIL

Fields/Solvers > Drag (Drag runtime command, defaults) with nothing selected: a dragField at the origin.

- unsupported: mel Drag
- query out_att: Maya 1, ours not reached
- query out_f: Maya ('dragField1'), ours not reached
- query out_mag: Maya 0.05, ours not reached
- transforms missing in ours: dragField1
- selection: Maya ['dragField1'], ours []

### 1688_fd_gravity: FAIL

Fields/Solvers > Gravity (Gravity runtime command, defaults) with nothing selected: a gravityField at the origin.

- unsupported: mel Gravity
- query out_att: Maya 0, ours not reached
- query out_f: Maya ('gravityField1'), ours not reached
- query out_mag: Maya 9.8, ours not reached
- transforms missing in ours: gravityField1
- selection: Maya ['gravityField1'], ours []

### 1689_fd_newton: FAIL

Fields/Solvers > Newton (Newton runtime command, defaults) with nothing selected: a newtonField at the origin.

- unsupported: mel Newton
- query out_att: Maya 1, ours not reached
- query out_f: Maya ('newtonField1'), ours not reached
- query out_mag: Maya 5, ours not reached
- transforms missing in ours: newtonField1
- selection: Maya ['newtonField1'], ours []

### 1690_fd_radial: FAIL

Fields/Solvers > Radial (Radial runtime command, defaults) with nothing selected: a radialField at the origin.

- unsupported: mel Radial
- query out_att: Maya 1, ours not reached
- query out_f: Maya ('radialField1'), ours not reached
- query out_mag: Maya 5, ours not reached
- transforms missing in ours: radialField1
- selection: Maya ['radialField1'], ours []

### 1691_fd_turbulence: FAIL

Fields/Solvers > Turbulence (Turbulence runtime command, defaults) with nothing selected: a turbulenceField at the origin.

- unsupported: mel Turbulence
- query out_att: Maya 1, ours not reached
- query out_f: Maya ('turbulenceField1'), ours not reached
- query out_mag: Maya 5, ours not reached
- transforms missing in ours: turbulenceField1
- selection: Maya ['turbulenceField1'], ours []

### 1692_fd_uniform: FAIL

Fields/Solvers > Uniform (Uniform runtime command, defaults) with nothing selected: a uniformField at the origin.

- unsupported: mel Uniform
- query out_att: Maya 1, ours not reached
- query out_f: Maya ('uniformField1'), ours not reached
- query out_mag: Maya 5, ours not reached
- transforms missing in ours: uniformField1
- selection: Maya ['uniformField1'], ours []

### 1693_fd_vortex: FAIL

Fields/Solvers > Vortex (Vortex runtime command, defaults) with nothing selected: a vortexField at the origin.

- unsupported: mel Vortex
- query out_att: Maya 1, ours not reached
- query out_f: Maya ('vortexField1'), ours not reached
- query out_mag: Maya 5, ours not reached
- transforms missing in ours: vortexField1
- selection: Maya ['vortexField1'], ours []

### 1694_fd_air_on_object: FAIL

Fields/Solvers > Air (Air) with a cube selected: the field parented to the cube's position.

- unsupported: mel Air
- query out_f: Maya ('airField1'), ours not reached
- query out_par: Maya None, ours not reached
- transforms missing in ours: airField1
- selection: Maya ['airField1'], ours ['box']

### 1695_fd_active_rigid_body: FAIL

Fields/Solvers > Create Active Rigid Body (CreateActiveRigidBody) on a selected cube.

- unsupported: mel CreateActiveRigidBody
- query out_act: Maya True, ours not reached
- query out_rb: Maya ('rigidBody1'), ours not reached
- query out_solv: Maya ('rigidSolver'), ours not reached

### 1696_fd_passive_rigid_body: FAIL

Fields/Solvers > Create Passive Rigid Body (CreatePassiveRigidBody) on a selected cube.

- unsupported: mel CreatePassiveRigidBody
- query out_act: Maya False, ours not reached
- query out_rb: Maya ('rigidBody1'), ours not reached

### 1697_fd_pin_constraint: FAIL

Fields/Solvers > Create Pin Constraint (CreatePinConstraint) between two active rigid bodies.

- unsupported: mel CreateActiveRigidBody
- query out_c: Maya ('rigidPinConstraint1'), ours not reached
- query out_type: Maya 1, ours not reached
- transforms missing in ours: rigidPinConstraint1
- selection: Maya ['rigidPinConstraint1'], ours ['boxA', 'boxB']

### 1698_fd_hinge_constraint: FAIL

Fields/Solvers > Create Hinge Constraint (CreateHingeConstraint) between two active rigid bodies.

- unsupported: mel CreateActiveRigidBody
- query out_c: Maya ('rigidHingeConstraint1'), ours not reached
- query out_type: Maya 8, ours not reached
- transforms missing in ours: rigidHingeConstraint1
- selection: Maya ['rigidHingeConstraint1'], ours ['boxA', 'boxB']

### 1699_fd_spring_constraint: FAIL

Fields/Solvers > Create Spring Constraint (CreateSpringConstraint) between two active rigid bodies.

- unsupported: mel CreateActiveRigidBody
- query out_c: Maya ('rigidSpringConstraint1'), ours not reached
- query out_type: Maya 7, ours not reached
- transforms missing in ours: rigidSpringConstraint1
- selection: Maya ['rigidSpringConstraint1'], ours ['boxA', 'boxB']

### 1700_fd_set_active_key: FAIL

Fields/Solvers > Set Active Key (SetActiveKey) at frame 5 on a passive rigid body.

- unsupported: mel CreatePassiveRigidBody
- query out_keys: Maya (1), ours not reached
- query out_t: Maya (5), ours not reached
- current time: Maya 5.0, ours 1.0

### 1701_fd_set_passive_key: FAIL

Fields/Solvers > Set Passive Key (SetPassiveKey) at frame 5 on an active rigid body.

- unsupported: mel CreateActiveRigidBody
- query out_keys: Maya (0), ours not reached
- query out_t: Maya (5), ours not reached
- current time: Maya 5.0, ours 1.0

### 1702_fd_break_rigid_connections: FAIL

Fields/Solvers > Break Rigid Body Connections (BreakRigidBodyConnection) on an active rigid body.

- unsupported: mel CreateActiveRigidBody
- query out_conn: Maya ('boxB'), ours not reached

### 1703_pb_range_start_end: UNVERIFIED

Playback > Set Range to > Start/End (PlaybackRangeStartEnd) after narrowing the playback range.

- unsupported: mel PlaybackRangeStartEnd
- query out_r: Maya (10, 20), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1704_df_curve_warp: UNVERIFIED

Deform > Curve Warp (CurveWarp: createCurveWarp) of a cylinder along a selected curve.

- unsupported: mel CurveWarp
- query out_def: Maya (), ours not reached
- query out_pt: Maya ((3, 0.4755, -0.1545), (2, 0.4755, -0.1545), (1, 0.4755, -0.1545)), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1705_df_morph: FAIL

Deform > Morph (Morph) of a selected base cube toward a selected target cube.

- unsupported: mel Morph
- query out_def: Maya ('morph1'), ours not reached
- query out_pt: Maya ((-0.5, -0.5, 0.5), (0.5, -0.5, 0.5), (-0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (-0.5, 0.5, -0.5), (0.5, 0.5, -0.5), (-0.5, -0.5, -0.5), (0.5, -0.5, -0.5)), ours not reached
- tgtShape: 2 of 8 vertices differ (max 0.5 cm)
-   vertex 3: Maya (3.5, 0.5, 0.5), ours (3.5, 1, 0.5)
-   vertex 2: Maya (2.5, 0.5, 0.5), ours (2.5, 1, 0.5)
- tgtShape history: Maya morph1, tweak1, polyCube2, polyCube1, ours polyCube2
- selection: Maya ['tgt', 'base', 'morph1'], ours ['tgt', 'base']

### 1708_dp_polygon_reset_display: UNVERIFIED

Display > Polygons > Reset Display (PolyDisplayReset) after turning on borders, normals and face centres.

- unsupported: mel PolyDisplayReset
- query out_d: Maya (True, True, True, False), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1709_ky_add_time_warp: FAIL

Key > Scene Time Warp > Add Scene Time Warp (AddTimeWarp) on a keyed cube.

- unsupported: mel AddTimeWarp
- query out_curve: Maya ('timewarp'), ours not reached
- query out_en: Maya True, ours not reached
- selection: Maya ['timewarp'], ours ['box']

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1710_ky_delete_time_warp: FAIL

Key > Scene Time Warp > Delete Scene Time Warp (DeleteTimeWarp) after adding one.

- unsupported: mel AddTimeWarp
- query out_en: Maya False, ours not reached
- selection: Maya [], ours ['box']

- note: box.translateX tangents: Maya auto/auto, ours auto_clamped/auto_clamped

### 1711_se_all_particles: FAIL

Select > All by Type > Particles (SelectAllParticles).

- unsupported: particle
- query out_sel: Maya ('parts'), ours not reached
- transforms missing in ours: parts
- selection: Maya ['parts'], ours ['box']

### 1712_se_all_nparticles: FAIL

Select > All by Type > nParticles (SelectAllNParticles).

- unsupported: nParticle
- query out_sel: Maya ('nparts'), ours not reached
- transforms missing in ours: nparts, nucleus1
- selection: Maya ['nparts'], ours ['box']

### 1713_se_all_ncloths: FAIL

Select > All by Type > nCloths (SelectAllNCloths).

- unsupported: mel createNCloth
- query out_sel: Maya ('nCloth1'), ours not reached
- transforms missing in ours: nCloth1, nRigid1, nucleus1
- cloth shape: Maya 'outputCloth1', ours 'clothShape'
- Maya names the shape outputCloth1, ours clothShape
- selection: Maya ['nCloth1'], ours ['cloth']

### 1714_se_all_nrigids: FAIL

Select > All by Type > nRigids (SelectAllNRigids).

- unsupported: mel createNCloth
- query out_sel: Maya ('nRigid1'), ours not reached
- transforms missing in ours: nCloth1, nRigid1, nucleus1
- cloth shape: Maya 'outputCloth1', ours 'clothShape'
- Maya names the shape outputCloth1, ours clothShape
- selection: Maya ['nRigid1'], ours ['cloth']

### 1715_se_all_rigid_bodies: FAIL

Select > All by Type > Rigid Bodies (SelectAllRigidBodies).

- unsupported: mel CreateActiveRigidBody
- query out_sel: Maya ('boxA', 'boxB'), ours not reached

### 1716_ed_delete_all_particles: FAIL

Edit > Delete All by Type > Particles (DeleteAllParticles).

- unsupported: particle
- query out_n: Maya (0, 0, 0, 0, 0), ours not reached
- query out_t: Maya ('box'), ours not reached
- selection: Maya [], ours ['box']

### 1717_ed_delete_all_nparticles: FAIL

Edit > Delete All by Type > nParticles (DeleteAllNParticles).

- unsupported: nParticle
- query out_n: Maya (0, 0, 0, 0, 0), ours not reached
- query out_t: Maya ('box', 'nparts', 'nucleus1'), ours not reached
- transforms missing in ours: nparts, nucleus1
- selection: Maya ['nparts'], ours ['box']

### 1718_ed_delete_all_ncloths: FAIL

Edit > Delete All by Type > nCloths (DeleteAllNCloths).

- unsupported: mel createNCloth
- query out_n: Maya (1, 0, 0, 1, 0), ours not reached
- query out_t: Maya ('box', 'cloth', 'nRigid1', 'nucleus1'), ours not reached
- transforms missing in ours: nRigid1, nucleus1
- selection: Maya ['nRigid1'], ours ['cloth']

### 1719_ed_delete_all_nrigids: FAIL

Edit > Delete All by Type > nRigids (DeleteAllNRigids).

- unsupported: mel createNCloth
- query out_n: Maya (1, 0, 1, 0, 0), ours not reached
- query out_t: Maya ('box', 'cloth', 'nCloth1', 'nucleus1'), ours not reached
- transforms missing in ours: nCloth1, nucleus1
- cloth shape: Maya 'outputCloth1', ours 'clothShape'
- Maya names the shape outputCloth1, ours clothShape
- selection: Maya [], ours ['cloth']

### 1720_ed_delete_all_rigid_bodies: FAIL

Edit > Delete All by Type > Rigid Bodies (DeleteAllRigidBodies).

- unsupported: mel CreateActiveRigidBody
- query out_n: Maya (0, 0, 0, 0, 0), ours not reached
- query out_t: Maya ('boxA', 'boxB'), ours not reached

### 1721_ed_delete_rigid_bodies: FAIL

Edit > Delete by Type > Rigid Bodies (DeleteRigidBodies) on one of two rigid-body cubes.

- unsupported: mel CreateActiveRigidBody
- query out_n: Maya 2, ours not reached
- selection: Maya ['boxB'], ours ['boxA', 'boxB']

### 1722_fd_rigid_interpenetration: UNVERIFIED

Fields/Solvers > Set Rigid Body Interpenetration (SetRigidBodyInterpenetration) on two rigid bodies.

- unsupported: mel CreateActiveRigidBody
- query out_c: Maya (), ours not reached
- query out_ign: Maya (False, False), ours not reached

- note: unverified: the runtime command left the scene unchanged in headless mayapy: record in GUI Maya (gui_record.py)

### 1723_fd_create_rigid_solver: FAIL

Fields/Solvers > Create Rigid Body Solver (CreateRigidBodySolver: rigidSolver -create).

- unsupported: mel CreateRigidBodySolver
- query out_s: Maya ('rigidSolver'), ours not reached

### 1724_np_make_collide: FAIL

nParticles > Make Collide (nClothMakeCollide) on a selected cube: an nRigid and a nucleus.

- unsupported: mel nClothMakeCollide
- query out_nu: Maya ('nucleus1'), ours not reached
- query out_r: Maya ('nRigidShape1'), ours not reached
- transforms missing in ours: nRigid1, nucleus1
- selection: Maya ['nRigid1'], ours ['box']

### 1725_np_soft_body: FAIL

nParticles > Soft Body (soft -convert, the menu's default: make soft) of a plane.

- unsupported: soft
- query out_kids: Maya ('pParticle', 'pShape'), ours not reached
- query out_s: Maya ('pParticle'), ours not reached
- transforms missing in ours: pParticle
- pShape history: Maya polyPlane1, time1, ours polyPlane1

### 1726_np_emit_from_object: FAIL

nParticles > Emit from Object (EmitFromObject, defaults) on a selected sphere.

- unsupported: mel EmitFromObject
- query out_e: Maya ('emitter1'), ours not reached
- query out_par: Maya ('ball'), ours not reached
- transforms missing in ours: emitter1, particle1
- selection: Maya ['emitter1'], ours ['ball']

### 1727_np_instancer: FAIL

nParticles > Instancer (particleInstancer) of a cube on three nParticles.

- unsupported: nParticle
- query out_i: Maya 'instancer1', ours not reached
- query out_types: Maya ('instancer1'), ours not reached
- transforms missing in ours: instancer1, nparts, nucleus1
- selection: Maya ['nparts'], ours ['box']

### 1728_np_fill_object: FAIL

nParticles > Fill Object (ParticleFill, defaults) of a cube.

- unsupported: mel ParticleFill
- query out_n: Maya (1715), ours not reached
- transforms missing in ours: nParticle1, nucleus1
- selection: Maya ['nParticle1'], ours ['box']

### 1729_fx_fire: FAIL

Effects > Fire (Fire, defaults) on a selected sphere: emitter, particles and fields.

- unsupported: mel Fire
- query out_types: Maya ('dragField', 'gravityField', 'particle', 'pointEmitter', 'turbulenceField'), ours not reached
- transforms missing in ours: dragField1, emitter1, gravityField1, group1, particle1, particleShape1_fireDirection, particleShape1_fireOrientation, place3dTexture1, turbulenceField1
- constraints (owner, type): Maya [('particleShape1_fireOrientation', 'aimConstraint')], ours []
- selection: Maya ['particle1'], ours ['ball']

- note: constraint names: Maya ['particleShape1_fireOrientation_aimConstraint1'], ours []
