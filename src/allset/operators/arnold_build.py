# SPDX-License-Identifier: GPL-3.0-or-later
"""Blender side of the kit's Arnold (MtoA) nodes (command_line/cmds_arnold_ops.py keeps Maya's attributes and
connections; this module turns them into something Cycles / EEVEE render).

Shaders (Blender materials; the meaning of each parameter is Arnold's documented one):
- aiStandardSurface / aiCarPaint / aiToon / aiStandard / aiOpenPBRSurface -> Principled BSDF: Base Color = baseColor x
  base (subsurfaceColor blended in by subsurface), Metallic = metalness, Diffuse Roughness, Roughness =
  specularRoughness, IOR = specularIOR, Specular IOR Level = specular / 2 (Blender's 0.5 = full Fresnel), Specular Tint,
  Anisotropic, Anisotropic Rotation = specularRotation / 2 (Arnold 0-1 = 180 degrees), Transmission Weight,
  Subsurface Weight / Radius / Scale (scene length) / Anisotropy / method (diffusion = Christensen-Burley,
  randomwalk = Random Walk, randomwalk_v2 = Random Walk (Skin)), Coat Weight / Tint / Roughness / IOR / Normal,
  Sheen Weight / Tint / Roughness, Emission Strength / Color, Thin Film Thickness (nm) / IOR, Alpha = opacity
  (average), Normal = normalCamera's network (aiNormalMap / aiBump2d / aiBump3d), Tangent.
- aiLambert -> Diffuse BSDF (KdColor x Kd), aiFlat -> Emission (unlit colour), aiStandardHair -> Principled Hair BSDF
  (melanin parametrisation, or base colour when melanin is 0), aiMixShader -> Mix Shader (mode add -> Add Shader),
  aiLayerShader -> Mix Shaders layer over layer (enable / mix), aiTwoSided -> front / back by Backfacing,
  aiShadowMatte / aiMatte -> Holdout, aiAmbientOcclusion -> Ambient Occlusion between black and white, aiUtility ->
  Emission of its colour, aiWireframe -> Wireframe between fill and line colour, aiStandardVolume -> Principled Volume
  (Volume output). Every material keeps a Principled BSDF (the kit's material tools find the material by it).
- textures / utilities on a shader input: aiImage (Image Texture: filename, colour space Raw -> Non-Color, wrap,
  closest filter, multiply / offset, UV set), aiNoise (Noise Texture), aiCellNoise (Voronoi), aiCheckerboard
  (Checker), aiRampRgb / aiRampFloat (Color Ramp on its input or a UV direction), aiColorCorrect (gamma, hue /
  saturation, exposure, contrast, multiply / add, invert), aiRange (linear remap, smoothstep), aiClamp, aiNormalMap
  (Normal Map, strength), aiBump2d / aiBump3d (Bump: bumpHeight as distance), aiFacingRatio (1 - Layer Weight
  Facing), aiCurvature (Pointiness), aiUserDataColor / Float (Attribute), aiTriplanar (box projection of its aiImage),
  aiMultiply / aiAdd / aiSubtract / aiDivide / aiMin / aiMax, aiComposite, aiLayerRgba, aiColorToFloat,
  aiAmbientOcclusion. Any other node passes its first colour input through, or its value.
Lights: aiAreaLight -> Area light (quad / disk; size 2 Maya units like Maya's area light; power = pi x intensity x
2^exposure, x the quad's area when normalize is off), aiPhotometricLight -> Point light (power 4 pi x intensity x
2^exposure; aiFilename -> an IES Texture), aiLightPortal -> Area light used as a Cycles portal, aiSkyDomeLight ->
the World (Background: colour, its aiImage as an Environment Texture or aiPhysicalSky as a Sky Texture, strength =
intensity x 2^exposure); light colour, shadows (aiCastShadows), spread (x 180 degrees), max bounces.
Render settings: defaultArnoldRenderOptions -> Cycles (samples = AASamples^2, adaptive sampling / threshold / max,
bounce depths, transparency depth, sample clamp, motion blur, threads, seed lock), defaultArnoldDriver -> output format
(exr / tif / png / jpeg, EXR codec, half / full float, PNG bit depth), aiAOV nodes on aovList -> view-layer passes
(diffuse, specular, transmission, sss, emission, N, P, Z, albedo, motionvector, AO, shadow_matte ...) or a custom
shader AOV. Arnold attributes of Maya meshes: visibility in camera / diffuse / specular / transmission / volume rays,
aiMatte (holdout), aiSubdivType / aiSubdivIterations (an "Arnold Subdivision" render-only Subdivision Surface
modifier).
These are documented equivalents, not Arnold's renderer: pixels differ from Arnold renders."""

import math

import bpy

def _register_preview():
    """The Arnold Subdivision modifier is render-time subdivision, not a Maya history node (display.PREVIEW_NAMES)."""
    from . import display
    if SUBDIV not in display.PREVIEW_NAMES:
        display.PREVIEW_NAMES = tuple(display.PREVIEW_NAMES) + (SUBDIV,)


TAG = "allset_ai_built"           # node made by this module in a material / world / light tree
SUBDIV = "Arnold Subdivision"
PASSES_PROP = "allset_ai_passes"  # view layer: passes / AOV names this module turned on


def _ops():
    from ..command_line import cmds_arnold_ops
    return cmds_arnold_ops


def _ad():
    from ..command_line import arnold_data
    return arnold_data


def _split(text):
    from ..command_line.cmds_nodes import split_plug
    return split_plug(str(text))


# --- values ------------------------------------------------------------------------------------------------------------

def val(node, attr, default=None):
    """Value of ``attr`` on Arnold node ``node`` (a tuple for a compound); ``default`` when it has none."""
    ops = _ops()
    rf = ops.ref(node, attr)
    if rf is None:
        return default
    try:
        if rf.compound:
            return tuple(float(ops.leaf_value(node, k)) for k in rf.children())[:3]
        v = ops.leaf_value(node, rf)
    except (RuntimeError, TypeError, ValueError):
        return default
    return default if v is None else v


def source(node, attr):
    """(source Node or None, source attribute, source plug text) connected to ``attr`` (or its first child)."""
    ops = _ops()
    rf = ops.ref(node, attr)
    if rf is None:
        return None
    for plug in [rf.name] + (rf.children() if rf.compound else []):
        s = ops._source_of(f"{node.name}.{plug}")
        if s is not None:
            sn, sa = _split(s)
            return ops.find(sn), sa, s
    return None


def has(node, attr):
    return _ops().ref(node, attr) is not None


# --- sync entry points ---------------------------------------------------------------------------------------------------

def sync(node):
    """Rebuild what Blender shows for an Arnold node and everything downstream of it."""
    ops = _ops()
    seen = set()
    todo = [node]
    while todo:
        n = todo.pop()
        if n is None or n.name in seen:
            continue
        seen.add(n.name)
        if n.kind == 'mat':
            build_material(n)
        elif n.kind == 'shape':
            build_light(n)
        elif n.type in ("aiOptions", "aiAOVDriver", "aiAOVFilter", "aiAOV"):
            build_render()
        for _s, sp, dp in ops.conns():
            if _split(sp)[0] == n.name:
                dn = _split(dp)[0]
                d = ops.find(dn)
                if d is not None:
                    todo.append(d)
                else:
                    sync_dest(dp)


def sync_dest(dst):
    """A Maya node's plug fed by an Arnold node (displacementShader, a Maya material ...): nothing to rebuild yet
    beyond the Arnold side."""
    return None


def sync_ext(ext_node):
    """ai* attributes of a Maya node: mesh visibility / matte / subdivision; render settings."""
    ob = ext_node.owner if isinstance(ext_node.owner, bpy.types.Object) else None
    if ob is None or ob.type != 'MESH':
        return
    ops = _ops()

    def v(attr, default):
        rf = _ad().resolve(ext_node.key, attr)
        if rf is None:
            return default
        st = ext_node.store()
        if attr in st:
            return ops._plain(st[attr])
        return rf.rec.get("v", default)
    vis = getattr(ob, "visible_diffuse", None)
    if vis is not None:
        ob.visible_diffuse = bool(v("aiVisibleInDiffuseReflection", True))
        ob.visible_glossy = bool(v("aiVisibleInSpecularReflection", True))
        ob.visible_transmission = bool(v("aiVisibleInDiffuseTransmission", True)) and \
            bool(v("aiVisibleInSpecularTransmission", True))
        ob.visible_volume_scatter = bool(v("aiVisibleInVolume", True))
    if hasattr(ob, "is_holdout"):
        ob.is_holdout = bool(v("aiMatte", False))
    _register_preview()
    kind = int(v("aiSubdivType", 0) or 0)
    iters = int(v("aiSubdivIterations", 1) or 0)
    mod = ob.modifiers.get(SUBDIV)
    if kind and iters:
        if mod is None:
            mod = ob.modifiers.new(SUBDIV, 'SUBSURF')
        mod.subdivision_type = 'SIMPLE' if kind == 2 else 'CATMULL_CLARK'
        mod.render_levels = iters
        mod.levels = 0
        mod.show_viewport = False
    elif mod is not None:
        ob.modifiers.remove(mod)


def on_delete(node):
    if node.type == "aiAOV" or node.type == "aiOptions":
        build_render()


# --- materials ---------------------------------------------------------------------------------------------------------

def _clear(tree):
    for n in list(tree.nodes):
        if n.get(TAG) or n.type in ('OUTPUT_MATERIAL',):
            tree.nodes.remove(n)


def _principled(tree):
    return next((n for n in tree.nodes if n.type == 'BSDF_PRINCIPLED' and not n.get(TAG)), None)


class _Ctx:
    """Building one material tree: node placement and a cache of built source sockets."""

    def __init__(self, tree):
        self.tree = tree
        self.cache = {}
        self.col = {}

    def new(self, idname, depth=1):
        n = self.tree.nodes.new(idname)
        n[TAG] = 1
        row = self.col.get(depth, 0)
        self.col[depth] = row + 1
        n.location = (-320 * depth, 300 - 220 * row)
        return n

    def link(self, out, inp):
        if out is not None and inp is not None:
            self.tree.links.new(out, inp)


def build_material(node):
    mat = node.owner
    if mat is None or mat.node_tree is None:
        try:
            mat.use_nodes = True
        except AttributeError:
            return
    tree = mat.node_tree
    _clear(tree)
    main = _principled(tree)
    if main is None:
        main = tree.nodes.new("ShaderNodeBsdfPrincipled")
    main.location = (0, 300)
    out = tree.nodes.new("ShaderNodeOutputMaterial")
    out[TAG] = 1
    out.location = (320, 300)
    ctx = _Ctx(tree)
    ctx.main = main
    sock, volume = shader_socket(ctx, node, 1, main)
    if volume:
        ctx.link(sock, out.inputs["Volume"])
    else:
        ctx.link(sock, out.inputs["Surface"])
    _display_colour(mat, node)


def _display_colour(mat, node):
    for attr in ("baseColor", "KdColor", "color", "lineColor", "white"):
        if has(node, attr):
            c = val(node, attr)
            if isinstance(c, tuple) and len(c) >= 3:
                w = float(val(node, "base", 1.0)) if attr == "baseColor" and has(node, "base") else 1.0
                try:
                    mat.diffuse_color = (c[0] * w, c[1] * w, c[2] * w, 1.0)
                except (TypeError, AttributeError):
                    pass
            return


_PRINCIPLED = (   # Arnold attribute, Principled input, scale
    ("metalness", "Metallic", 1.0), ("diffuseRoughness", "Diffuse Roughness", 1.0),
    ("specularRoughness", "Roughness", 1.0), ("specularIOR", "IOR", 1.0), ("specular", "Specular IOR Level", 0.5),
    ("specularColor", "Specular Tint", 1.0), ("specularAnisotropy", "Anisotropic", 1.0),
    ("specularRotation", "Anisotropic Rotation", 0.5), ("transmission", "Transmission Weight", 1.0),
    ("subsurface", "Subsurface Weight", 1.0), ("subsurfaceRadius", "Subsurface Radius", 1.0),
    ("subsurfaceAnisotropy", "Subsurface Anisotropy", 1.0), ("coat", "Coat Weight", 1.0),
    ("coatColor", "Coat Tint", 1.0), ("coatRoughness", "Coat Roughness", 1.0), ("coatIOR", "Coat IOR", 1.0),
    ("sheen", "Sheen Weight", 1.0), ("sheenColor", "Sheen Tint", 1.0), ("sheenRoughness", "Sheen Roughness", 1.0),
    ("emission", "Emission Strength", 1.0), ("emissionColor", "Emission Color", 1.0),
    ("thinFilmThickness", "Thin Film Thickness", 1.0), ("thinFilmIOR", "Thin Film IOR", 1.0),
    ("IOR", "IOR", 1.0), ("baseRoughness", "Diffuse Roughness", 1.0))
_SSS = {0: 'BURLEY', 1: 'RANDOM_WALK', 2: 'RANDOM_WALK_SKIN'}


def _set_input(sock, value, scale=1.0):
    if sock is None or not hasattr(sock, "default_value"):
        return
    dv = sock.default_value
    if hasattr(dv, "__len__"):
        vals = list(value) if isinstance(value, (tuple, list)) else [float(value)] * 3
        vals = [float(x) * scale for x in vals[:3]]
        n = len(dv)
        sock.default_value = (vals + [1.0])[:n] if n == 4 else (vals + [0.0] * n)[:n]
    else:
        v = sum(value) / len(value) if isinstance(value, (tuple, list)) else value
        sock.default_value = float(v) * scale


def feed(ctx, node, attr, sock, scale=1.0, depth=2):
    """``sock`` = the attribute's network (linked) or its value."""
    if sock is None or not has(node, attr):
        return
    src = source(node, attr)
    if src is not None:
        out = source_socket(ctx, src, depth)
        if out is not None:
            if scale != 1.0:
                out = _scaled(ctx, out, scale, depth)
            ctx.link(out, sock)
            return
    _set_input(sock, val(node, attr, 0.0), scale)


def _scaled(ctx, out, scale, depth):
    if out.type in ('RGBA', 'VECTOR'):
        m = ctx.new("ShaderNodeVectorMath", depth)
        m.operation = 'SCALE'
        ctx.link(out, m.inputs[0])
        m.inputs["Scale"].default_value = scale
        return m.outputs[0]
    m = ctx.new("ShaderNodeMath", depth)
    m.operation = 'MULTIPLY'
    ctx.link(out, m.inputs[0])
    m.inputs[1].default_value = scale
    return m.outputs[0]


def _weighted_colour(ctx, node, colour_attr, weight_attr, sock, depth=2):
    """``sock`` = colour x weight (a Mix Multiply when the colour has a network)."""
    w = float(val(node, weight_attr, 1.0)) if weight_attr and has(node, weight_attr) else 1.0
    src = source(node, colour_attr)
    if src is not None:
        out = source_socket(ctx, src, depth)
        if out is not None:
            if abs(w - 1.0) > 1e-9:
                out = _scaled(ctx, out, w, depth)
            ctx.link(out, sock)
            return
    _set_input(sock, val(node, colour_attr, (0.8, 0.8, 0.8)), w)


def _principled_from(ctx, node, bsdf):
    from ..command_line.cmds_shim import linear_factor
    if has(node, "baseColor"):
        _weighted_colour(ctx, node, "baseColor", "base", bsdf.inputs["Base Color"])
        sss = float(val(node, "subsurface", 0.0)) if has(node, "subsurface") else 0.0
        if sss > 0.0 and source(node, "baseColor") is None and has(node, "subsurfaceColor"):
            b = val(node, "baseColor", (0.8,) * 3)
            w = float(val(node, "base", 1.0))
            s = val(node, "subsurfaceColor", (1.0,) * 3)
            _set_input(bsdf.inputs["Base Color"], tuple(b[i] * w * (1 - sss) + s[i] * sss for i in range(3)))
    elif has(node, "KdColor"):
        _weighted_colour(ctx, node, "KdColor", "Kd", bsdf.inputs["Base Color"])
    elif has(node, "color"):
        _weighted_colour(ctx, node, "color", "Kd" if has(node, "Kd") else None, bsdf.inputs["Base Color"])
    for attr, inp, scale in _PRINCIPLED:
        if has(node, attr):
            feed(ctx, node, attr, bsdf.inputs.get(inp), scale)
    if has(node, "subsurfaceScale"):
        try:
            k = linear_factor()
        except Exception:
            k = 1.0
        feed(ctx, node, "subsurfaceScale", bsdf.inputs.get("Subsurface Scale"), k)
    if has(node, "subsurfaceType"):
        try:
            bsdf.subsurface_method = _SSS.get(int(val(node, "subsurfaceType", 1)), 'RANDOM_WALK')
        except (TypeError, AttributeError):
            pass
    if has(node, "opacity"):
        src = source(node, "opacity")
        if src is not None:
            out = source_socket(ctx, src, 2)
            if out is not None:
                bw = ctx.new("ShaderNodeRGBToBW", 2)
                ctx.link(out, bw.inputs[0])
                ctx.link(bw.outputs[0], bsdf.inputs["Alpha"])
        else:
            _set_input(bsdf.inputs["Alpha"], val(node, "opacity", (1.0, 1.0, 1.0)))
    for attr, inp in (("normalCamera", "Normal"), ("coatNormal", "Coat Normal"), ("tangent", "Tangent")):
        if has(node, attr):
            src = source(node, attr)
            if src is not None:
                ctx.link(source_socket(ctx, src, 2), bsdf.inputs.get(inp))


def shader_socket(ctx, node, depth, bsdf=None):
    """(shader output socket, is volume) of Arnold shader ``node`` built in ``ctx.tree``."""
    t = node.type
    key = ("shader", node.name)
    if key in ctx.cache:
        return ctx.cache[key]
    volume = False
    if bsdf is None:
        bsdf_needed = t in _PRINCIPLED_TYPES or t not in _SHADERS
        bsdf = ctx.new("ShaderNodeBsdfPrincipled", depth) if bsdf_needed else None
    if t in _SHADERS:
        out, volume = _SHADERS[t](ctx, node, depth, bsdf)
    else:
        _principled_from(ctx, node, bsdf)
        out = bsdf.outputs[0]
    ctx.cache[key] = (out, volume)
    return out, volume


_PRINCIPLED_TYPES = ("aiStandardSurface", "aiCarPaint", "aiToon", "aiStandard", "aiOpenPBRSurface", "aiSkin",
                     "aiStandardHair_", "aiDiffuse", "aiSpecular")


def _sh_principled(ctx, node, depth, bsdf):
    _principled_from(ctx, node, bsdf)
    return bsdf.outputs[0], False


def _sh_lambert(ctx, node, depth, bsdf):
    d = ctx.new("ShaderNodeBsdfDiffuse", depth)
    _weighted_colour(ctx, node, "KdColor", "Kd", d.inputs["Color"])
    if bsdf is not None:
        _weighted_colour(ctx, node, "KdColor", "Kd", bsdf.inputs["Base Color"])
    src = source(node, "normalCamera")
    if src is not None:
        ctx.link(source_socket(ctx, src, depth + 1), d.inputs["Normal"])
    return _with_opacity(ctx, node, d.outputs[0], depth), False


def _with_opacity(ctx, node, out, depth):
    if not has(node, "opacity") or source(node, "opacity") is None and \
            all(abs(c - 1.0) < 1e-9 for c in val(node, "opacity", (1.0, 1.0, 1.0))):
        return out
    mix = ctx.new("ShaderNodeMixShader", depth)
    tr = ctx.new("ShaderNodeBsdfTransparent", depth + 1)
    src = source(node, "opacity")
    if src is not None:
        bw = ctx.new("ShaderNodeRGBToBW", depth + 1)
        ctx.link(source_socket(ctx, src, depth + 2), bw.inputs[0])
        ctx.link(bw.outputs[0], mix.inputs[0])
    else:
        o = val(node, "opacity", (1.0, 1.0, 1.0))
        mix.inputs[0].default_value = sum(o) / 3.0
    ctx.link(tr.outputs[0], mix.inputs[1])
    ctx.link(out, mix.inputs[2])
    return mix.outputs[0]


def _sh_flat(ctx, node, depth, bsdf):
    e = ctx.new("ShaderNodeEmission", depth)
    feed(ctx, node, "color", e.inputs["Color"])
    e.inputs["Strength"].default_value = 1.0
    if bsdf is not None:
        _set_input(bsdf.inputs["Base Color"], val(node, "color", (1.0,) * 3))
    return e.outputs[0], False


def _sh_hair(ctx, node, depth, bsdf):
    h = ctx.new("ShaderNodeBsdfHairPrincipled", depth)
    melanin = float(val(node, "melanin", 1.0))
    try:
        h.parametrization = 'MELANIN' if melanin > 0.0 else 'COLOR'
    except (TypeError, AttributeError):
        pass
    _set_input(h.inputs.get("Melanin"), melanin)
    feed(ctx, node, "melaninRedness", h.inputs.get("Melanin Redness"))
    _weighted_colour(ctx, node, "baseColor", "base", h.inputs.get("Color"))
    feed(ctx, node, "roughness", h.inputs.get("Roughness"))
    feed(ctx, node, "roughnessAzimuthal", h.inputs.get("Radial Roughness"))
    feed(ctx, node, "ior", h.inputs.get("IOR"))
    feed(ctx, node, "melaninRandomize", h.inputs.get("Random Color"))
    if bsdf is not None:
        _set_input(bsdf.inputs["Base Color"], val(node, "baseColor", (1.0,) * 3))
    return h.outputs[0], False


def _input_shader(ctx, node, attr, depth):
    src = source(node, attr)
    if src is not None and src[0] is not None and src[0].kind == 'mat':
        return shader_socket(ctx, src[0], depth + 1)[0]
    if src is not None and src[0] is not None:
        out = source_socket(ctx, src, depth + 1)
        if out is not None:
            e = ctx.new("ShaderNodeEmission", depth + 1)
            ctx.link(out, e.inputs["Color"])
            return e.outputs[0]
    c = val(node, attr, (0.0, 0.0, 0.0))
    e = ctx.new("ShaderNodeEmission", depth + 1)
    _set_input(e.inputs["Color"], c if isinstance(c, tuple) else (0.0,) * 3)
    return e.outputs[0]


def _sh_mix(ctx, node, depth, bsdf):
    a = _input_shader(ctx, node, "shader1", depth)
    b = _input_shader(ctx, node, "shader2", depth)
    if int(val(node, "mode", 0)) == 1:
        add = ctx.new("ShaderNodeAddShader", depth)
        ctx.link(a, add.inputs[0])
        ctx.link(b, add.inputs[1])
        return add.outputs[0], False
    mix = ctx.new("ShaderNodeMixShader", depth)
    feed(ctx, node, "mix", mix.inputs[0])
    ctx.link(a, mix.inputs[1])
    ctx.link(b, mix.inputs[2])
    return mix.outputs[0], False


def _sh_layer(ctx, node, depth, bsdf):
    out = None
    for i in range(1, 9):
        if not bool(val(node, f"enable{i}", True)):
            continue
        if source(node, f"input{i}") is None and out is not None:
            continue
        if source(node, f"input{i}") is None:
            continue
        layer = _input_shader(ctx, node, f"input{i}", depth)
        if out is None:
            out = layer
            continue
        mix = ctx.new("ShaderNodeMixShader", depth)
        feed(ctx, node, f"mix{i}", mix.inputs[0])
        ctx.link(out, mix.inputs[1])
        ctx.link(layer, mix.inputs[2])
        out = mix.outputs[0]
    if out is None:
        out = _input_shader(ctx, node, "input1", depth)
    return out, False


def _sh_two_sided(ctx, node, depth, bsdf):
    geo = ctx.new("ShaderNodeNewGeometry", depth + 1)
    mix = ctx.new("ShaderNodeMixShader", depth)
    ctx.link(geo.outputs["Backfacing"], mix.inputs[0])
    ctx.link(_input_shader(ctx, node, "front", depth), mix.inputs[1])
    ctx.link(_input_shader(ctx, node, "back", depth), mix.inputs[2])
    return mix.outputs[0], False


def _sh_holdout(ctx, node, depth, bsdf):
    return ctx.new("ShaderNodeHoldout", depth).outputs[0], False


def _sh_ao(ctx, node, depth, bsdf):
    ao = ctx.new("ShaderNodeAmbientOcclusion", depth + 1)
    _set_input(ao.inputs.get("Distance"), float(val(node, "farClip", 100.0)))
    mix = ctx.new("ShaderNodeMix", depth + 1)
    mix.data_type = 'RGBA'
    ctx.link(ao.outputs["AO"], mix.inputs["Factor"])
    feed(ctx, node, "black", mix.inputs["A"])
    feed(ctx, node, "white", mix.inputs["B"])
    e = ctx.new("ShaderNodeEmission", depth)
    ctx.link(mix.outputs["Result"], e.inputs["Color"])
    return e.outputs[0], False


def _sh_utility(ctx, node, depth, bsdf):
    e = ctx.new("ShaderNodeEmission", depth)
    feed(ctx, node, "color", e.inputs["Color"])
    return e.outputs[0], False


def _sh_wire(ctx, node, depth, bsdf):
    w = ctx.new("ShaderNodeWireframe", depth + 1)
    w.use_pixel_size = int(val(node, "rasterSpace", 1)) == 1
    w.inputs["Size"].default_value = float(val(node, "lineWidth", 1.0))
    mix = ctx.new("ShaderNodeMix", depth + 1)
    mix.data_type = 'RGBA'
    ctx.link(w.outputs[0], mix.inputs["Factor"])
    feed(ctx, node, "fillColor", mix.inputs["A"])
    feed(ctx, node, "lineColor", mix.inputs["B"])
    e = ctx.new("ShaderNodeEmission", depth)
    ctx.link(mix.outputs["Result"], e.inputs["Color"])
    return e.outputs[0], False


def _sh_volume(ctx, node, depth, bsdf):
    v = ctx.new("ShaderNodeVolumePrincipled", depth)
    feed(ctx, node, "density", v.inputs.get("Density"))
    feed(ctx, node, "scatterColor", v.inputs.get("Color"))
    feed(ctx, node, "scatterAnisotropy", v.inputs.get("Anisotropy"))
    feed(ctx, node, "emission", v.inputs.get("Emission Strength"))
    feed(ctx, node, "emissionColor", v.inputs.get("Emission Color"))
    feed(ctx, node, "blackbodyIntensity", v.inputs.get("Blackbody Intensity"))
    feed(ctx, node, "temperature", v.inputs.get("Temperature"))
    return v.outputs[0], True


def _sh_switch(ctx, node, depth, bsdf):
    for attr in ("camera", "input0", "shader", "passthrough", "input1"):
        if has(node, attr) and source(node, attr) is not None:
            return _input_shader(ctx, node, attr, depth), False
    _principled_from(ctx, node, bsdf)
    return bsdf.outputs[0], False


_SHADERS = {
    "aiStandardSurface": _sh_principled, "aiCarPaint": _sh_principled, "aiToon": _sh_principled,
    "aiStandard": _sh_principled, "aiOpenPBRSurface": _sh_principled, "aiSkin": _sh_principled,
    "aiLambert": _sh_lambert, "aiFlat": _sh_flat, "aiStandardHair": _sh_hair, "aiHair": _sh_hair,
    "aiMixShader": _sh_mix, "aiLayerShader": _sh_layer, "aiTwoSided": _sh_two_sided, "aiShadowMatte": _sh_holdout,
    "aiMatte": _sh_holdout, "aiAmbientOcclusion": _sh_ao, "aiUtility": _sh_utility, "aiWireframe": _sh_wire,
    "aiStandardVolume": _sh_volume, "aiRaySwitch": _sh_switch, "aiSwitch": _sh_switch, "aiPassthrough": _sh_switch,
}


# --- textures / utilities -------------------------------------------------------------------------------------------

_CHANNEL = {"R": 0, "G": 1, "B": 2, "X": 0, "Y": 1, "Z": 2, "A": 3}


def source_socket(ctx, src, depth):
    """Blender output socket for a connection source (Node, attribute, plug text)."""
    node, attr, _plug = src
    if node is None:
        return None
    if node.kind == 'mat':
        out = ctx.new("ShaderNodeRGB", depth)
        _set_input(out.outputs[0], val(node, "baseColor", val(node, "color", (0.8,) * 3)))
        return out.outputs[0]
    rf = _ops().ref(node, attr)
    if rf is None:
        return None
    base_out = rf.rec.get("p") or rf.base
    channel = None
    if rf.rec.get("p") and not rf.compound:
        parent_rec = _ad().rec(node.type, rf.rec["p"])
        kids = parent_rec.get("ch") or [] if parent_rec else []
        if attr in kids:
            channel = kids.index(attr)
    key = (node.name, base_out)
    if key not in ctx.cache:
        builder = _TEXTURES.get(node.type, _tex_passthrough)
        try:
            ctx.cache[key] = builder(ctx, node, base_out, depth)
        except (KeyError, AttributeError, TypeError, ValueError, RuntimeError) as ex:
            print("arnold: %s not built: %r" % (node.name, ex))
            ctx.cache[key] = None
    out = ctx.cache[key]
    if out is None:
        return None
    if channel is not None:
        if channel == 3:
            return out
        sep = ctx.new("ShaderNodeSeparateColor" if out.type == 'RGBA' else "ShaderNodeSeparateXYZ", depth)
        ctx.link(out, sep.inputs[0])
        return sep.outputs[channel]
    return out


def _const_colour(ctx, colour, depth):
    n = ctx.new("ShaderNodeRGB", depth)
    _set_input(n.outputs[0], colour)
    return n.outputs[0]


def _colour_in(ctx, node, attr, depth):
    """Socket of a colour input: its network, or a constant node."""
    src = source(node, attr)
    if src is not None:
        out = source_socket(ctx, src, depth + 1)
        if out is not None:
            return out
    v = val(node, attr, (0.0, 0.0, 0.0))
    return _const_colour(ctx, v if isinstance(v, tuple) else (float(v),) * 3, depth + 1)


def _float_in(ctx, node, attr, depth):
    src = source(node, attr)
    if src is not None:
        out = source_socket(ctx, src, depth + 1)
        if out is not None:
            return out
    n = ctx.new("ShaderNodeValue", depth + 1)
    n.outputs[0].default_value = float(val(node, attr, 0.0))
    return n.outputs[0]


def _image(path):
    import os
    if not path:
        return None
    full = bpy.path.abspath(path)
    for im in bpy.data.images:
        if bpy.path.abspath(im.filepath) == full:
            return im
    if os.path.exists(full):
        try:
            return bpy.data.images.load(full, check_existing=True)
        except RuntimeError:
            pass
    im = bpy.data.images.new(os.path.basename(path) or "aiImage", 4, 4)
    im.source = 'FILE'
    im.filepath = path
    return im


_WRAP = {0: 'REPEAT', 1: 'MIRROR', 2: 'CLIP', 3: 'EXTEND', 4: 'CLIP', 5: 'REPEAT'}


def _tex_image(ctx, node, out, depth, projection=None):
    n = ctx.new("ShaderNodeTexImage", depth)
    im = _image(val(node, "filename", ""))
    if im is not None:
        n.image = im
        cs = val(node, "colorSpace", "")
        try:
            if cs and cs.lower() in ("raw", "linear", "non-color", "data"):
                im.colorspace_settings.name = 'Non-Color'
        except TypeError:
            pass
    n.extension = _WRAP.get(int(val(node, "swrap", 0)), 'REPEAT')
    if int(val(node, "filter", 3)) == 0:
        n.interpolation = 'Closest'
    if projection:
        n.projection = 'BOX'
        n.projection_blend = 0.2
        tc = ctx.new("ShaderNodeTexCoord", depth + 1)
        ctx.link(tc.outputs["Object"], n.inputs["Vector"])
    else:
        uvset = val(node, "uvset", "")
        sscale, tscale = float(val(node, "sscale", 1.0)), float(val(node, "tscale", 1.0))
        soff, toff = float(val(node, "soffset", 0.0)), float(val(node, "toffset", 0.0))
        if uvset or abs(sscale - 1) > 1e-9 or abs(tscale - 1) > 1e-9 or soff or toff:
            uv = ctx.new("ShaderNodeUVMap", depth + 1)
            if uvset:
                uv.uv_map = uvset
            mp = ctx.new("ShaderNodeMapping", depth + 1)
            mp.inputs["Scale"].default_value = (sscale, tscale, 1.0)
            mp.inputs["Location"].default_value = (soff, toff, 0.0)
            ctx.link(uv.outputs[0], mp.inputs["Vector"])
            ctx.link(mp.outputs[0], n.inputs["Vector"])
    if out == "outAlpha":
        return n.outputs["Alpha"]
    colour = n.outputs["Color"]
    mul, off = val(node, "multiply", (1.0, 1.0, 1.0)), val(node, "offset", (0.0, 0.0, 0.0))
    if any(abs(c - 1.0) > 1e-9 for c in mul) or any(abs(c) > 1e-9 for c in off):
        m = ctx.new("ShaderNodeVectorMath", depth)
        m.operation = 'MULTIPLY_ADD'
        ctx.link(colour, m.inputs[0])
        m.inputs[1].default_value = mul
        m.inputs[2].default_value = off
        colour = m.outputs[0]
    return colour


def _tex_noise(ctx, node, out, depth):
    n = ctx.new("ShaderNodeTexNoise", depth + 1)
    n.inputs["Scale"].default_value = 1.0 / max(1e-6, float((val(node, "scale", (1.0,) * 3) or (1.0,))[0]))
    n.inputs["Detail"].default_value = max(0.0, float(val(node, "octaves", 1)) - 1.0)
    n.inputs["Distortion"].default_value = float(val(node, "distortion", 0.0))
    if "Lacunarity" in n.inputs:
        n.inputs["Lacunarity"].default_value = float(val(node, "lacunarity", 1.92))
    mix = ctx.new("ShaderNodeMix", depth)
    mix.data_type = 'RGBA'
    amp = ctx.new("ShaderNodeMath", depth)
    amp.operation = 'MULTIPLY'
    ctx.link(n.outputs["Fac"], amp.inputs[0])
    amp.inputs[1].default_value = float(val(node, "amplitude", 1.0))
    ctx.link(amp.outputs[0], mix.inputs["Factor"])
    ctx.link(_colour_in(ctx, node, "color1", depth), mix.inputs["A"])
    ctx.link(_colour_in(ctx, node, "color2", depth), mix.inputs["B"])
    return mix.outputs["Result"]


def _tex_cell(ctx, node, out, depth):
    n = ctx.new("ShaderNodeTexVoronoi", depth + 1)
    n.inputs["Scale"].default_value = 1.0 / max(1e-6, float((val(node, "scale", (1.0,) * 3) or (1.0,))[0]))
    if "Randomness" in n.inputs:
        n.inputs["Randomness"].default_value = float(val(node, "randomness", 1.0))
    mix = ctx.new("ShaderNodeMix", depth)
    mix.data_type = 'RGBA'
    ctx.link(n.outputs["Distance"], mix.inputs["Factor"])
    ctx.link(_colour_in(ctx, node, "color", depth), mix.inputs["A"])
    _set_input(mix.inputs["B"], (0.0, 0.0, 0.0))
    return mix.outputs["Result"]


def _tex_checker(ctx, node, out, depth):
    n = ctx.new("ShaderNodeTexChecker", depth)
    ctx.link(_colour_in(ctx, node, "color1", depth), n.inputs["Color1"])
    ctx.link(_colour_in(ctx, node, "color2", depth), n.inputs["Color2"])
    n.inputs["Scale"].default_value = 2.0 * float(val(node, "uFrequency", 1.0))
    return n.outputs["Color"]


_INTERP = {0: 'CONSTANT', 1: 'LINEAR', 2: 'EASE', 3: 'CARDINAL', 4: 'B_SPLINE', 5: 'LINEAR', 6: 'LINEAR'}


def _tex_ramp(ctx, node, out, depth):
    ops = _ops()
    rf = ops.ref(node, "ramp")
    idx = ops.multi_indices(node, rf) if rf is not None else []
    cr = ctx.new("ShaderNodeValToRGB", depth)
    pts = []
    for i in idx:
        pos = float(val(node, f"ramp[{i}].ramp_Position", 0.0))
        if node.type == "aiRampFloat":
            v = float(val(node, f"ramp[{i}].ramp_FloatValue", 0.0))
            col = (v, v, v)
        else:
            col = val(node, f"ramp[{i}].ramp_Color", (0.0, 0.0, 0.0))
        interp = int(val(node, f"ramp[{i}].ramp_Interp", 1))
        pts.append((pos, col, interp))
    pts.sort(key=lambda p: p[0])
    els = cr.color_ramp.elements
    if pts:
        while len(els) > len(pts):
            els.remove(els[-1])
        while len(els) < len(pts):
            els.new(0.0)
        for el, (pos, col, _i) in zip(els, pts):
            el.position = max(0.0, min(1.0, pos))
            el.color = (*[float(c) for c in col[:3]], 1.0)
        cr.color_ramp.interpolation = _INTERP.get(pts[0][2], 'LINEAR')
    if source(node, "input") is not None:
        ctx.link(_float_in(ctx, node, "input", depth), cr.inputs["Fac"])
    else:
        t = int(val(node, "type", 0))
        uv = ctx.new("ShaderNodeTexCoord", depth + 1)
        sep = ctx.new("ShaderNodeSeparateXYZ", depth + 1)
        ctx.link(uv.outputs["UV"], sep.inputs[0])
        if t == 3:       # custom: the input value
            cr.inputs["Fac"].default_value = float(val(node, "input", 0.0))
        else:
            ctx.link(sep.outputs[1 if t in (0, 2) else 0], cr.inputs["Fac"])
    if node.type == "aiRampFloat":
        bw = ctx.new("ShaderNodeRGBToBW", depth)
        ctx.link(cr.outputs["Color"], bw.inputs[0])
        return bw.outputs[0]
    return cr.outputs["Color"]


def _tex_color_correct(ctx, node, out, depth):
    cur = _colour_in(ctx, node, "input", depth)
    gamma = float(val(node, "gamma", 1.0))
    if abs(gamma - 1.0) > 1e-9:
        g = ctx.new("ShaderNodeGamma", depth)
        ctx.link(cur, g.inputs["Color"])
        g.inputs["Gamma"].default_value = 1.0 / max(gamma, 1e-6)
        cur = g.outputs[0]
    hue, sat, expo = float(val(node, "hueShift", 0.0)), float(val(node, "saturation", 1.0)), \
        float(val(node, "exposure", 0.0))
    if abs(hue) > 1e-9 or abs(sat - 1.0) > 1e-9 or abs(expo) > 1e-9:
        h = ctx.new("ShaderNodeHueSaturation", depth)
        ctx.link(cur, h.inputs["Color"])
        h.inputs["Hue"].default_value = (0.5 + hue) % 1.0
        h.inputs["Saturation"].default_value = sat
        h.inputs["Value"].default_value = 2.0 ** expo
        cur = h.outputs[0]
    contrast = float(val(node, "contrast", 1.0))
    if abs(contrast - 1.0) > 1e-9:
        b = ctx.new("ShaderNodeBrightContrast", depth)
        ctx.link(cur, b.inputs["Color"])
        b.inputs["Contrast"].default_value = contrast - 1.0
        cur = b.outputs[0]
    mul, add = val(node, "multiply", (1.0,) * 3), val(node, "add", (0.0,) * 3)
    if any(abs(c - 1.0) > 1e-9 for c in mul) or any(abs(c) > 1e-9 for c in add):
        m = ctx.new("ShaderNodeVectorMath", depth)
        m.operation = 'MULTIPLY_ADD'
        ctx.link(cur, m.inputs[0])
        m.inputs[1].default_value = mul
        m.inputs[2].default_value = add
        cur = m.outputs[0]
    if bool(val(node, "invert", False)):
        i = ctx.new("ShaderNodeInvert", depth)
        ctx.link(cur, i.inputs["Color"])
        cur = i.outputs[0]
    return cur


def _tex_range(ctx, node, out, depth):
    cur = _colour_in(ctx, node, "input", depth)
    i0, i1 = float(val(node, "inputMin", 0.0)), float(val(node, "inputMax", 1.0))
    o0, o1 = float(val(node, "outputMin", 0.0)), float(val(node, "outputMax", 1.0))
    a = (o1 - o0) / (i1 - i0) if abs(i1 - i0) > 1e-12 else 0.0
    m = ctx.new("ShaderNodeVectorMath", depth)
    m.operation = 'MULTIPLY_ADD'
    ctx.link(cur, m.inputs[0])
    m.inputs[1].default_value = (a, a, a)
    m.inputs[2].default_value = (o0 - i0 * a,) * 3
    return m.outputs[0]


def _tex_clamp(ctx, node, out, depth):
    cur = _colour_in(ctx, node, "input", depth)
    lo, hi = float(val(node, "min", 0.0)), float(val(node, "max", 1.0))
    a = ctx.new("ShaderNodeVectorMath", depth)
    a.operation = 'MAXIMUM'
    ctx.link(cur, a.inputs[0])
    a.inputs[1].default_value = (lo,) * 3
    b = ctx.new("ShaderNodeVectorMath", depth)
    b.operation = 'MINIMUM'
    ctx.link(a.outputs[0], b.inputs[0])
    b.inputs[1].default_value = (hi,) * 3
    return b.outputs[0]


def _tex_normal_map(ctx, node, out, depth):
    n = ctx.new("ShaderNodeNormalMap", depth)
    n.inputs["Strength"].default_value = float(val(node, "strength", 1.0))
    if not bool(val(node, "tangentSpace", True)):
        n.space = 'OBJECT'
    ctx.link(_colour_in(ctx, node, "input", depth), n.inputs["Color"])
    return n.outputs[0]


def _tex_bump(ctx, node, out, depth):
    b = ctx.new("ShaderNodeBump", depth)
    b.inputs["Distance"].default_value = float(val(node, "bumpHeight", 1.0))
    src = source(node, "bumpMap")
    if src is not None:
        h = source_socket(ctx, src, depth + 1)
        if h is not None:
            ctx.link(h, b.inputs["Height"])
    src = source(node, "normal")
    if src is not None:
        ctx.link(source_socket(ctx, src, depth + 1), b.inputs["Normal"])
    return b.outputs[0]


def _tex_facing(ctx, node, out, depth):
    lw = ctx.new("ShaderNodeLayerWeight", depth + 1)
    inv = ctx.new("ShaderNodeMath", depth)
    inv.operation = 'SUBTRACT'
    inv.inputs[0].default_value = 1.0
    ctx.link(lw.outputs["Facing"], inv.inputs[1])
    cur = inv.outputs[0]
    if bool(val(node, "invert", False)):
        i2 = ctx.new("ShaderNodeMath", depth)
        i2.operation = 'SUBTRACT'
        i2.inputs[0].default_value = 1.0
        ctx.link(cur, i2.inputs[1])
        cur = i2.outputs[0]
    return cur


def _tex_curvature(ctx, node, out, depth):
    g = ctx.new("ShaderNodeNewGeometry", depth + 1)
    mr = ctx.new("ShaderNodeMapRange", depth)
    ctx.link(g.outputs["Pointiness"], mr.inputs["Value"])
    mr.inputs["From Min"].default_value = 0.5
    mr.inputs["From Max"].default_value = 1.0
    return mr.outputs[0]


def _tex_user_data(ctx, node, out, depth):
    a = ctx.new("ShaderNodeAttribute", depth)
    a.attribute_name = str(val(node, "attribute", "") or "")
    if node.type in ("aiUserDataFloat", "aiUserDataInt", "aiUserDataBool"):
        return a.outputs["Fac"]
    if node.type in ("aiUserDataVector", "aiUserDataVec2"):
        return a.outputs["Vector"]
    return a.outputs["Color"]


def _tex_ao(ctx, node, out, depth):
    ao = ctx.new("ShaderNodeAmbientOcclusion", depth)
    mix = ctx.new("ShaderNodeMix", depth)
    mix.data_type = 'RGBA'
    ctx.link(ao.outputs["AO"], mix.inputs["Factor"])
    feed(ctx, node, "black", mix.inputs["A"])
    feed(ctx, node, "white", mix.inputs["B"])
    return mix.outputs["Result"]


def _tex_triplanar(ctx, node, out, depth):
    src = source(node, "input")
    if src is not None and src[0] is not None and src[0].type == "aiImage":
        return _tex_image(ctx, src[0], "outColor", depth, projection='BOX')
    return _colour_in(ctx, node, "input", depth)


def _math2(op):
    def build(ctx, node, out, depth):
        m = ctx.new("ShaderNodeVectorMath", depth)
        m.operation = op
        ctx.link(_colour_in(ctx, node, "input1", depth), m.inputs[0])
        ctx.link(_colour_in(ctx, node, "input2", depth), m.inputs[1])
        return m.outputs[0]
    return build


_COMPOSITE = {0: 'MIX', 1: 'MIX', 2: 'ADD', 3: 'MULTIPLY', 4: 'SUBTRACT', 5: 'DIFFERENCE', 6: 'SCREEN',
              7: 'OVERLAY', 8: 'DARKEN', 9: 'LIGHTEN'}


def _tex_composite(ctx, node, out, depth):
    mix = ctx.new("ShaderNodeMix", depth)
    mix.data_type = 'RGBA'
    mix.blend_type = _COMPOSITE.get(int(val(node, "operation", 0)), 'MIX')
    mix.inputs["Factor"].default_value = 1.0
    ctx.link(_colour_in(ctx, node, "B", depth), mix.inputs["A"])
    ctx.link(_colour_in(ctx, node, "A", depth), mix.inputs["B"])
    return mix.outputs["Result"]


def _tex_layer_rgba(ctx, node, out, depth):
    cur = None
    for i in range(1, 9):
        if not bool(val(node, f"enable{i}", True)) or (source(node, f"input{i}") is None and i > 1):
            continue
        layer = _colour_in(ctx, node, f"input{i}", depth)
        if cur is None:
            cur = layer
            continue
        mix = ctx.new("ShaderNodeMix", depth)
        mix.data_type = 'RGBA'
        feed(ctx, node, f"mix{i}", mix.inputs["Factor"])
        ctx.link(cur, mix.inputs["A"])
        ctx.link(layer, mix.inputs["B"])
        cur = mix.outputs["Result"]
    return cur if cur is not None else _colour_in(ctx, node, "input1", depth)


def _tex_to_float(ctx, node, out, depth):
    bw = ctx.new("ShaderNodeRGBToBW", depth)
    ctx.link(_colour_in(ctx, node, "input", depth), bw.inputs[0])
    return bw.outputs[0]


def _tex_physical_sky(ctx, node, out, depth):
    sky = ctx.new("ShaderNodeTexSky", depth)
    _sky_settings(sky, node)
    return sky.outputs[0]


def _sky_settings(sky, node):
    for kind in ('HOSEK_WILKIE', 'NISHITA', 'SINGLE_SCATTERING', 'MULTIPLE_SCATTERING', 'PREETHAM'):
        try:
            sky.sky_type = kind
            break
        except TypeError:
            continue
    elev = math.radians(float(val(node, "elevation", 45.0)))
    azim = math.radians(float(val(node, "azimuth", 90.0)))
    if hasattr(sky, "turbidity"):
        sky.turbidity = max(1.0, float(val(node, "turbidity", 3.0)))
    if hasattr(sky, "ground_albedo"):
        g = val(node, "groundAlbedo", (0.1, 0.1, 0.1))
        sky.ground_albedo = sum(g) / 3.0 if isinstance(g, tuple) else float(g)
    if hasattr(sky, "sun_direction"):
        sky.sun_direction = (math.cos(elev) * math.sin(azim), math.cos(elev) * math.cos(azim), math.sin(elev))
    if hasattr(sky, "sun_elevation"):
        sky.sun_elevation = elev
    if hasattr(sky, "sun_rotation"):
        sky.sun_rotation = azim
    if hasattr(sky, "sun_disc"):
        sky.sun_disc = bool(val(node, "enableSun", True))


def _tex_passthrough(ctx, node, out, depth):
    for attr in ("input", "input1", "color", "A", "inputR"):
        if has(node, attr) and source(node, attr) is not None:
            return _colour_in(ctx, node, attr, depth)
    if has(node, out):
        v = val(node, out, (0.0, 0.0, 0.0))
        if isinstance(v, tuple):
            return _const_colour(ctx, v, depth)
        n = ctx.new("ShaderNodeValue", depth)
        n.outputs[0].default_value = float(v)
        return n.outputs[0]
    return None


_TEXTURES = {
    "aiImage": _tex_image, "aiNoise": _tex_noise, "aiCellNoise": _tex_cell, "aiCheckerboard": _tex_checker,
    "aiRampRgb": _tex_ramp, "aiRampFloat": _tex_ramp, "aiColorCorrect": _tex_color_correct, "aiRange": _tex_range,
    "aiClamp": _tex_clamp, "aiNormalMap": _tex_normal_map, "aiBump2d": _tex_bump, "aiBump3d": _tex_bump,
    "aiFacingRatio": _tex_facing, "aiCurvature": _tex_curvature, "aiUserDataColor": _tex_user_data,
    "aiUserDataFloat": _tex_user_data, "aiUserDataInt": _tex_user_data, "aiUserDataBool": _tex_user_data,
    "aiUserDataVector": _tex_user_data, "aiUserDataVec2": _tex_user_data, "aiAmbientOcclusion": _tex_ao,
    "aiTriplanar": _tex_triplanar, "aiMultiply": _math2('MULTIPLY'), "aiAdd": _math2('ADD'),
    "aiSubtract": _math2('SUBTRACT'), "aiDivide": _math2('DIVIDE'), "aiMin": _math2('MINIMUM'),
    "aiMax": _math2('MAXIMUM'), "aiComposite": _tex_composite, "aiLayerRgba": _tex_layer_rgba,
    "aiColorToFloat": _tex_to_float, "aiPhysicalSky": _tex_physical_sky,
}


# --- lights / world ---------------------------------------------------------------------------------------------------

def build_light(node):
    ob = node.owner
    t = node.type
    if t == "aiSkyDomeLight":
        build_world(node)
        return
    if ob is None or ob.type != 'LIGHT' or ob.data is None:
        return
    light = ob.data
    intensity = float(val(node, "intensity", 1.0))
    exposure = float(val(node, "aiExposure", 0.0))
    power = intensity * 2.0 ** exposure
    colour = val(node, "color", (1.0, 1.0, 1.0))
    if isinstance(colour, tuple):
        light.color = colour[:3]
    try:
        from ..command_line.cmds_shim import linear_factor
        k = linear_factor()
    except Exception:
        k = 1.0
    if light.type == 'AREA':
        shape = str(val(node, "aiTranslator", "quad") or "quad")
        light.shape = 'DISK' if shape == "disk" else 'RECTANGLE' if shape != "cylinder" else 'ELLIPSE'
        light.size = 2.0 * k
        if light.shape == 'RECTANGLE':
            light.size_y = 2.0 * k
        area = 4.0 if light.shape == 'RECTANGLE' else math.pi
        light.energy = math.pi * power * (1.0 if bool(val(node, "aiNormalize", True)) else area)
        if hasattr(light, "spread"):
            light.spread = max(0.0, min(1.0, float(val(node, "aiSpread", 1.0)))) * math.pi
        if t == "aiLightPortal":
            cyc = getattr(light, "cycles", None)
            if cyc is not None and hasattr(cyc, "is_portal"):
                cyc.is_portal = True
    elif light.type == 'POINT':
        light.energy = 4.0 * math.pi * power
        path = str(val(node, "aiFilename", "") or "")
        if path:
            _ies(light, path)
    light.use_shadow = bool(val(node, "aiCastShadows", True))
    cyc = getattr(light, "cycles", None)
    if cyc is not None and hasattr(cyc, "max_bounces"):
        cyc.max_bounces = int(val(node, "aiMaxBounces", 999))


def _ies(light, path):
    light.use_nodes = True
    tree = light.node_tree
    ies = next((n for n in tree.nodes if n.type == 'TEX_IES'), None)
    if ies is None:
        ies = tree.nodes.new("ShaderNodeTexIES")
        ies[TAG] = 1
        em = next((n for n in tree.nodes if n.type == 'EMISSION'), None)
        if em is not None:
            tree.links.new(ies.outputs[0], em.inputs["Strength"])
    ies.mode = 'EXTERNAL'
    ies.filepath = path


def build_world(node):
    scene = bpy.context.scene
    world = scene.world
    if world is None:
        world = bpy.data.worlds.new("World")
        scene.world = world
    world.use_nodes = True
    tree = world.node_tree
    for n in list(tree.nodes):
        if n.get(TAG):
            tree.nodes.remove(n)
    ctx = _Ctx(tree)
    bg = next((n for n in tree.nodes if n.type == 'BACKGROUND'), None) or ctx.new("ShaderNodeBackground", 0)
    for link in list(bg.inputs["Color"].links):
        tree.links.remove(link)
    out = next((n for n in tree.nodes if n.type == 'OUTPUT_WORLD'), None)
    if out is None:
        out = ctx.new("ShaderNodeOutputWorld", 0)
        out.location = (300, 300)
    strength = float(val(node, "intensity", 1.0)) * 2.0 ** float(val(node, "aiExposure", 0.0))
    bg.inputs["Strength"].default_value = strength
    src = source(node, "color")
    if src is not None and src[0] is not None and src[0].type == "aiImage":
        env = ctx.new("ShaderNodeTexEnvironment", 1)
        im = _image(val(src[0], "filename", ""))
        if im is not None:
            env.image = im
        ctx.link(env.outputs["Color"], bg.inputs["Color"])
    elif src is not None:
        ctx.link(source_socket(ctx, src, 1), bg.inputs["Color"])
    else:
        _set_input(bg.inputs["Color"], val(node, "color", (1.0, 1.0, 1.0)))
    ctx.link(bg.outputs[0], out.inputs["Surface"])


# --- render settings ---------------------------------------------------------------------------------------------------

_AOV_PASSES = {   # Arnold AOV name -> view-layer pass flags (Cycles)
    "diffuse": ("use_pass_diffuse_direct", "use_pass_diffuse_indirect", "use_pass_diffuse_color"),
    "diffuse_direct": ("use_pass_diffuse_direct",), "diffuse_indirect": ("use_pass_diffuse_indirect",),
    "diffuse_albedo": ("use_pass_diffuse_color",), "albedo": ("use_pass_diffuse_color",),
    "specular": ("use_pass_glossy_direct", "use_pass_glossy_indirect", "use_pass_glossy_color"),
    "specular_direct": ("use_pass_glossy_direct",), "specular_indirect": ("use_pass_glossy_indirect",),
    "specular_albedo": ("use_pass_glossy_color",),
    "transmission": ("use_pass_transmission_direct", "use_pass_transmission_indirect",
                     "use_pass_transmission_color"),
    "transmission_direct": ("use_pass_transmission_direct",),
    "transmission_indirect": ("use_pass_transmission_indirect",),
    "emission": ("use_pass_emit",), "background": ("use_pass_environment",), "N": ("use_pass_normal",),
    "P": ("use_pass_position",), "Z": ("use_pass_z",), "motionvector": ("use_pass_vector",),
    "AO": ("use_pass_ambient_occlusion",), "shadow_matte": ("use_pass_shadow",), "ID": ("use_pass_object_index",),
    "sss": ("use_pass_subsurface_direct", "use_pass_subsurface_indirect", "use_pass_subsurface_color"),
    "volume": ("use_pass_volume_direct", "use_pass_volume_indirect"),
    "crypto_object": ("use_pass_cryptomatte_object",), "crypto_material": ("use_pass_cryptomatte_material",),
    "crypto_asset": ("use_pass_cryptomatte_asset",), "coat": ("use_pass_glossy_direct",),
}
_FORMATS = {"exr": 'OPEN_EXR', "deepexr": 'OPEN_EXR', "tif": 'TIFF', "png": 'PNG', "jpeg": 'JPEG', "jpg": 'JPEG'}
_EXR_CODECS = {0: 'NONE', 1: 'RLE', 2: 'ZIPS', 3: 'ZIP', 4: 'PIZ', 5: 'PXR24', 6: 'B44', 7: 'B44A', 8: 'DWAA',
               9: 'DWAB'}


def _setattr(obj, name, value):
    if obj is not None and hasattr(obj, name):
        try:
            setattr(obj, name, value)
        except (TypeError, ValueError, AttributeError):
            pass


def build_render():
    ops = _ops()
    scene = bpy.context.scene
    opts = ops.find("defaultArnoldRenderOptions")
    cyc = getattr(scene, "cycles", None)
    if opts is not None and cyc is not None:
        aa = int(val(opts, "AASamples", 3))
        _setattr(cyc, "samples", max(1, aa * aa))
        _setattr(cyc, "use_adaptive_sampling", bool(val(opts, "enableAdaptiveSampling", False)))
        if bool(val(opts, "enableAdaptiveSampling", False)):
            amax = int(val(opts, "AASamplesMax", 20))
            _setattr(cyc, "samples", max(1, amax * amax))
            _setattr(cyc, "adaptive_min_samples", max(1, aa * aa))
        _setattr(cyc, "adaptive_threshold", float(val(opts, "AAAdaptiveThreshold", 0.015)))
        _setattr(cyc, "max_bounces", int(val(opts, "GITotalDepth", 10)))
        _setattr(cyc, "diffuse_bounces", int(val(opts, "GIDiffuseDepth", 1)))
        _setattr(cyc, "glossy_bounces", int(val(opts, "GISpecularDepth", 1)))
        _setattr(cyc, "transmission_bounces", int(val(opts, "GITransmissionDepth", 8)))
        _setattr(cyc, "volume_bounces", int(val(opts, "GIVolumeDepth", 0)))
        _setattr(cyc, "transparent_max_bounces", int(val(opts, "autoTransparencyDepth", 10)))
        clamp = float(val(opts, "AASampleClamp", 10.0)) if bool(val(opts, "use_sample_clamp", False)) else 0.0
        _setattr(cyc, "sample_clamp_direct", clamp)
        _setattr(cyc, "sample_clamp_indirect", clamp if bool(val(opts, "use_sample_clamp_AOVs", False)) or clamp
                 else 0.0)
        _setattr(cyc, "use_animated_seed", not bool(val(opts, "lock_sampling_noise", False)))
        _setattr(cyc, "blur_glossy", float(val(opts, "indirectSpecularBlur", 1.0)))
        r = scene.render
        _setattr(r, "use_motion_blur", bool(val(opts, "motion_blur_enable", False)))
        _setattr(r, "motion_blur_shutter", float(val(opts, "motion_frames", 0.5)))
        if bool(val(opts, "threads_autodetect", True)):
            _setattr(r, "threads_mode", 'AUTO')
        else:
            _setattr(r, "threads_mode", 'FIXED')
            _setattr(r, "threads", max(1, int(val(opts, "threads", 1)) if int(val(opts, "threads", 1)) > 0 else 1))
    drv = ops.find("defaultArnoldDriver")
    if drv is not None:
        fmt = _FORMATS.get(str(val(drv, "aiTranslator", "exr") or "exr"))
        img = scene.render.image_settings
        if fmt:
            _setattr(img, "file_format", fmt)
        if fmt == 'OPEN_EXR':
            _setattr(img, "exr_codec", _EXR_CODECS.get(int(val(drv, "exrCompression", 2)), 'ZIP'))
            _setattr(img, "color_depth", '16' if bool(val(drv, "halfPrecision", False)) else '32')
        elif fmt == 'PNG':
            _setattr(img, "color_depth", '16' if int(val(drv, "pngFormat", 0)) == 1 else '8')
    _sync_aovs(scene, opts)


def _sync_aovs(scene, opts):
    ops = _ops()
    vl = bpy.context.view_layer
    if vl is None:
        return
    before = list(vl.get(PASSES_PROP, []) or [])
    wanted = []
    if opts is not None:
        for _s, src, dst in ops.conns():
            dn, da = _split(dst)
            if dn == opts.name and da.startswith("aovList["):
                aov = ops.find(_split(src)[0])
                if aov is None or not bool(val(aov, "enabled", True)):
                    continue
                name = str(val(aov, "name", "") or "")
                wanted.append(name)
    on = []
    for name in wanted:
        flags = _AOV_PASSES.get(name)
        if flags:
            for f in flags:
                if hasattr(vl, f) and not getattr(vl, f):
                    _setattr(vl, f, True)
                    on.append(f)
                elif f in before:
                    on.append(f)
        elif name and name != "beauty" and hasattr(vl, "aovs"):
            if vl.aovs.get(name) is None:
                a = vl.aovs.add()
                a.name = name
            on.append("aov:" + name)
    for f in before:
        if f in on:
            continue
        if f.startswith("aov:"):
            a = vl.aovs.get(f[4:]) if hasattr(vl, "aovs") else None
            if a is not None:
                vl.aovs.remove(a)
        elif hasattr(vl, f):
            _setattr(vl, f, False)
    vl[PASSES_PROP] = on
