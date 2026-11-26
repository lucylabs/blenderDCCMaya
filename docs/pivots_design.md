# Separate pivots in LucyMaya (design, 2026-11-26)

Goal: remove the documented Blender limit "one pivot per object". A Maya transform has, besides translate / rotate /
scale / rotateOrder, a rotatePivot (rp), scalePivot (sp), rotatePivotTranslate (rpt), scalePivotTranslate (spt),
rotateAxis (ra) and shear (sh). Its local matrix (Autodesk xform / transform node docs, column vectors):

    M = T(t) T(rpt) T(rp) R Ra T(-rp) T(spt) T(sp) Sh S T(-sp)

(Autodesk transform node docs, row vectors: matrix = SP^-1 * S * SH * SP * ST * RP^-1 * RA * R * RP * RT * T, the
shear matrix with shxy at row 2 col 1, shxz row 3 col 1, shyz row 3 col 2, i.e. x' = x + xy y + xz z, y' = y + yz z
in column form; https://help.autodesk.com/cloudhelp/2024/ENU/Maya-Tech-Docs/Nodes/transform.html, read 2026-11-26.
The same order and shear layout were confirmed numerically against Maya 2027.3 worldMatrix in 35 probe cases.)

Blender's object matrix is only `T(location + delta_location) R S` (no shear, one origin). Before this change the kit
kept one pivot: the Blender origin, with `delta_location` = rp + rpt and the mesh stored relative to it. That is
exact only while rp = sp, spt = 0, ra = 0 and sh = 0, so `scale -p`, `xform -ws -piv` on a scaled object, Freeze of a
scaled object with a moved pivot, `spaceLocator -p` etc. came out wrong (parity rows 83, 93, 961 were LIMIT).

## Options

| | (a) pure add-on | (b) C/C++ patch to Blender |
|---|---|---|
| How | Store the six attributes as custom properties; make Blender's own state give M: mesh data / children's parent inverse re-expressed in a matrix G, `delta_location`, plus one targetless Pivot constraint (or drivers) for the term that turns with the object | Add the six attributes to `Object` DNA/RNA and compose them in `BKE_object_to_mat4` |
| Exactness | Exact for every rp / sp / rpt / spt with any (keyed) translate / rotate / scale, ra and sh with uniform or constant scale; see limits | Exact for everything, including keyed shear / rotateAxis with keyed non-uniform scale |
| Keyframing | Maya channels stay Blender's location / rotation / scale curves; pivot attributes are keyable custom properties (`["allset_rotatePivot"][0]`), drivers read them | Native RNA curves |
| Constraints / parenting | Blender constraints still apply after the kit's Pivot constraint; children carry G in their parent inverse, which every pivot edit keeps up to date | Native |
| Files | A .blend opens in stock Blender with the same look (the Pivot constraint, delta_location and data are ordinary Blender data); only keyed pivots need the add-on's drivers, which are plain simple expressions (no Python auto-run) | A .blend saved by the fork loses the pivots in stock Blender (unknown DNA is dropped: objects jump) |
| Distribution | Stays an extension for stock Blender 5.2 / 5.3 | LucyMaya needs its own Blender build per platform and per Blender release, plus rebasing the patch |
| Cost | ~900 lines of Python, no build | ~1-2 h build per platform, a fork to maintain; the kit's 930+ operators still need the same API work |

**Chosen: (a).** It is exact for everything the parity suite and the probes cover, keeps stock Blender and file
compatibility, and (b) would still need all of the Python-side work (xform, Freeze, Channel Box ...). A C patch stays
the fallback for the limits below if users hit them (CLAUDE.md "Long-term engine decision").

## How (a) works (`kit/src/allset/maya_pivots.py`)

- Storage on the Object, Maya axes, Blender units, degrees: `allset_rotatePivot`, `allset_scalePivot`,
  `allset_rotatePivotTranslate`, `allset_scalePivotTranslate`, `allset_rotateAxis`, `allset_shear` (xy, xz, yz).
  `allset_pivot_g` (16 floats) = G, the map from Maya object space to Blender data (marks a "model" object);
  `allset_pivot_dl` = the `delta_location` last written (a later edit of `delta_location` by older kit code makes the
  model stale: it is dropped and the object falls back to the single-pivot reading); `allset_pivot_origin` = a
  locator's localPosition.
- Blender channels stay Maya's translate / rotate / scale (Channel Box, curves, tools unchanged).
- `sync`: G = B^-1 M with B = T(t + rpt + rp + R Ra (spt + sp - rp)) R S, i.e. the data is stored relative to the
  scale pivot and re-expressed (mesh points, children's `matrix_parent_inverse`) whenever G changes. Then
  `delta_location` = rpt + rp + w and the term that turns with the object comes from a targetless **Pivot constraint**
  `allset_pivot` (first in the stack, Always Active, offset = -w, World space unparented / Local space parented): it
  adds R w - w, so B's translation becomes t + rpt + rp + R w with w = Ra (spt + sp - rp). Rotation keys, Blender's
  Rotate tool and drivers on rotate stay exact with no handler. When w = 0 (the common case: rp = sp, spt = 0) no
  constraint is added.
- Keyed pivots: drivers (simple expressions, no Python) on `delta_location` read the pivot properties; the
  constraint's offset driver also reads `scale`. Reading the object's own rotation from a driver on
  `delta_location` makes a dependency cycle in Blender 5.2 (tested); reading it from a constraint property does not.
- What a Pivot constraint can't do (a mirrored object, negative determinant: Blender's Pivot constraint takes a
  wrong rotation from it; rotateAxis / shear with a changing non-uniform scale): `delta_location` is written for the
  current channels and a depsgraph / frame-change handler plus every cmds command re-syncs (`follow`).
- Maya rules (all measured in Maya 2027.3 mayapy, 35 probe cases, `parity/probes/` style):
  - `xform -p` (preserve, default on): rp change -> rpt -= (I - R Ra) d; sp change -> spt -= (I - Sh S) d; ra change
    -> rotate takes it (R' = R Ra Ra'^-1); shear: no compensation. setAttr never compensates.
  - World-space pivot placement (`xform -ws -piv`, `move obj.rotatePivot obj.scalePivot`, `xform -cp` / `-cpc`, the
    D / Insert pivot edit): sp = M^-1(p) (object space), rp = the same point in the rotate pivot's space
    (spt + sp + Sh S (x - sp)), then preserve. Object space (`xform -piv`): rp = sp = the values.
  - `rotate -p`: rpt += p + dR (c0 - p) - c0 (c0 = t + rpt + rp, dR = R' R^-1). `scale -p`: spt += (R Ra)^-1
    (I - L' L^-1)(p - c0) + (K' K^-1 - I)(spt + sp - rp) (L = R Ra Sh S, K = Sh S).
  - Freeze (any of t / r / s): frozen channels to identity (r with ra, s with sh), data x' = M0^-1 M x (M0 = the new
    channels without pivots), sp' = M0^-1 M(sp), rp' = Sh S M0^-1 M(rp point), then rpt / spt by preserve from 0.
  - Reset Transformations: channels to identity and every pivot attribute to 0, data in place. Zero Pivot: pivots 0,
    translate takes the matrix translation. `move -rpr / -spr`: the rotate / scale pivot lands on the point.
  - `xform -q -piv` returns the scale pivot, then the rotate pivot.

## API (one module, for the .ma / MEL work)

`maya_pivots`: `ATTRS`, `SHORT`, `SCALARS` (rotatePivotX, rpx, shearXY, shxy ...), `has_model`, `get(ob, attr)`,
`set(ob, preserve=False, **attrs)`, `set_component`, `set_pivots`, `rotate_about`, `scale_about`, `maya_local`,
`maya_world`, `set_maya_world`, `world_rotate_pivot`, `world_scale_pivot`, `freeze`, `reset`, `zero`, `center`,
`key`, `local_position` / `set_local_position`, `blender_error` (test helper). Values: Maya axes, Blender units,
degrees. A .ma reader can call `set(ob, rotatePivot=..., scalePivot=..., rotatePivotTranslate=..., ...)` after
setting translate / rotate / scale (setAttr semantics, no compensation).

## Wiring

- `command_line/cmds_pivot_ops.py` wraps xform, move, rotate, scale, getAttr, setAttr, setKeyframe.
- `command_line/cmds_shim.py`: `_frame`, `maya_local`, `maya_world`, `set_maya_world`, `pivot_vector` defer to the
  model; registration of cmds_pivot_ops.
- `operators/freeze.py`: Freeze / Reset / shift_pivot (Center Pivot, Match Pivots, pivot moves) on model objects;
  shift_pivot on a scaled object turns it into a model object (that is where Maya's two pivots part).
- `operators/pivot.py`: the D / Insert pivot edit (`rewrite`) and Reset Pivot on model or scaled objects.
- `operators/parenting.py`: parent / unparent of a model object keep Maya's world matrix through the model.
- `command_line/cmds_dag.py`, `cmds_shape_attrs.py`: spaceLocator -p / localPosition through the model.
- Attribute Editor: Shear, Rotate Axis (Transform Attributes), Local Rotate Pivot, Local Scale Pivot (Pivots > Local
  Space), World Rotate / Scale Pivot (World Space). The Channel Box shows none of them (Maya: not keyable by default).
- Parity dump: the Pivot constraint is a kit part, a keyed pivot property curve is reported under Maya's name.

## Limits (documented, not hidden)

- Keyed rotateAxis / shear: evaluated through the follow handler, exact in the viewport after each frame change, not
  inside a single depsgraph evaluation (render of a frame range is fine; motion blur sub-frames are not).
- A keyed scalePivot together with a keyed scale: the `delta_location` driver uses the scale at the last sync (the
  constraint part is exact).
- Mirrored (negative-determinant) objects with rp != sp or spt != 0: re-synced by the handler, not by the depsgraph.
- Cameras / lights with rotateAxis or shear: their own view ignores ra / sh (no data to bake); their children are exact.
- Objects parented to a bone or vertices: static sync (no constraint).
- Modify > Bake Pivot keeps the kit's existing custom-orientation behaviour (Maya's BakeCustomPivot fails in mayapy
  and could not be measured).
- Changing the Up Axis display setting reinterprets stored pivot values (they are kept in Maya axes).
