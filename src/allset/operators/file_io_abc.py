# SPDX-License-Identifier: GPL-3.0-or-later
"""Maya's transform channels in an Alembic file (Ogawa): rotate order, pivots, locators.

Blender's Alembic reader gives each Xform a matrix only. Maya's AbcExport writes the transform as a stack of xform
ops (translate, rotatePivotTranslate, rotatePivot, rotateZ / Y / X in the rotate order, rotateAxis, the inverse
pivot, scalePivot ..., scale) and AbcImport rebuilds the channels from them, so the rotate order and pivots come
back. This module reads that stack with a small pure-Python reader of the Ogawa container (the public Alembic file
layout: groups of child offsets, data blocks, property headers) and returns file_io_xform ``Node`` values; it reads
nothing else (geometry stays Blender's).

Read only: Xform ``.ops`` / ``.vals`` (constant or animated, one sample per time sample), the time samplings, and
Maya's locator property (``locator``: localPosition, localScale). An HDF5 Alembic file (old format) is not read.
"""

import math
import struct

DATA = 1 << 63
_POD = {0: '?', 1: 'B', 2: 'b', 3: 'H', 4: 'h', 5: 'I', 6: 'i', 7: 'Q', 8: 'q', 9: 'e', 10: 'f', 11: 'd'}
# op type (high nibble) -> number of values: scale, translate, rotate (axis + angle), matrix, rotateX / Y / Z
_OP_SIZE = {0: 3, 1: 3, 2: 4, 3: 16, 4: 1, 5: 1, 6: 1}
_MAYA_ORDERS = ("xyz", "yzx", "zxy", "xzy", "yxz", "zyx")


class Archive:
    """The object tree of an Ogawa Alembic file: {name, md, props, children} per object."""

    def __init__(self, path):
        with open(path, "rb") as fh:
            self.b = fh.read()
        if self.b[:5] != b"Ogawa":
            raise ValueError("not an Ogawa Alembic file")
        root = self.group(self._u64(8))
        self.md = [""] + self._indexed(self.data(root[5]))
        self.times = self._time_samplings(self.data(root[4]))
        self.top = self._object(root[2], "", "")

    def _u64(self, p):
        return struct.unpack_from("<Q", self.b, p)[0]

    def group(self, pos):
        if pos == 0 or pos & DATA:
            return []
        return [self._u64(pos + 8 + 8 * i) for i in range(self._u64(pos))]

    def data(self, pos):
        pos &= ~DATA
        if pos == 0:
            return b""
        return self.b[pos + 8:pos + 8 + self._u64(pos)]

    @staticmethod
    def _indexed(d):
        out, p = [], 0
        while p < len(d):
            n = d[p]
            out.append(d[p + 1:p + 1 + n].decode("utf-8", "replace"))
            p += 1 + n
        return out

    @staticmethod
    def _time_samplings(d):
        """[(time per cycle, [start times])] per time sampling index."""
        out, p = [], 0
        while p + 16 <= len(d):
            _max, tpc, n = struct.unpack_from("<IdI", d, p)
            p += 16
            times = list(struct.unpack_from("<%dd" % n, d, p))
            p += 8 * n
            out.append((tpc, times))
        return out

    def _object(self, pos, name, md):
        ch = self.group(pos)
        ob = {"name": name, "md": md, "props": self._compound(ch[0]) if ch else {}, "children": []}
        if len(ch) > 1:
            hdr = self.data(ch[-1])[:-32]          # child headers, then two 16-byte hashes
            p, i = 0, 1
            while p < len(hdr) and i < len(ch) - 1:
                n = struct.unpack_from("<I", hdr, p)[0]
                p += 4
                cname = hdr[p:p + n].decode("utf-8", "replace")
                p += n
                mi = hdr[p]
                p += 1
                if mi == 0xff:
                    m = struct.unpack_from("<I", hdr, p)[0]
                    p += 4
                    cmd = hdr[p:p + m].decode("utf-8", "replace")
                    p += m
                else:
                    cmd = self.md[mi] if mi < len(self.md) else ""
                ob["children"].append(self._object(ch[i], cname, cmd))
                i += 1
        return ob

    def _compound(self, pos):
        ch = self.group(pos)
        if not ch:
            return {}
        hdr = self.data(ch[-1])
        out, p, i = {}, 0, 0
        base = (ch[-1] & ~DATA) + 8
        while p + 4 <= len(hdr) and i < len(ch) - 1:
            info = struct.unpack_from("<I", hdr, p)[0]
            info_at = base + p                    # file offset of the header's info word (``maya_xform_ops``)
            p += 4
            hint = (info >> 2) & 3
            fmt, size = ("B", 1) if hint == 0 else ("H", 2) if hint == 1 else ("I", 4)

            def uint():
                nonlocal p
                v = struct.unpack_from("<" + fmt, hdr, p)[0]
                p += size
                return v
            prop = {"type": info & 3, "info_at": info_at}
            if prop["type"] != 0:
                prop["pod"], prop["extent"] = (info >> 4) & 0xf, (info >> 12) & 0xff
                prop["n"] = uint()
                if info & 0x200:
                    prop["first"], prop["last"] = uint(), uint()
                elif info & 0x800:
                    prop["first"] = prop["last"] = 0
                else:
                    prop["first"], prop["last"] = 1, prop["n"] - 1
                prop["ts"] = uint() if info & 0x100 else 0
            n = uint()
            pname = hdr[p:p + n].decode("utf-8", "replace")
            p += n
            if (info >> 20) & 0xff == 0xff:
                p += uint()
            prop["pos"] = ch[i]
            if prop["type"] == 0:
                prop["props"] = self._compound(ch[i])
            out[pname] = prop
            i += 1
        return out

    def scalar(self, prop, index=0):
        """The POD values of sample ``index`` of a scalar property."""
        samples = self.group(prop["pos"])
        if not samples:
            return []
        if index < prop["first"] or prop["first"] == prop["last"] == 0:
            k = 0
        else:
            k = min(index, prop["last"]) - prop["first"] + 1
        d = self.data(samples[min(k, len(samples) - 1)])[16:]       # 16-byte sample key first
        code = _POD.get(prop["pod"])
        if code is None:
            return []
        n = len(d) // struct.calcsize(code)
        return list(struct.unpack_from("<%d%s" % (n, code), d, 0))

    def frame_of(self, prop, index, fps):
        tpc, starts = self.times[prop.get("ts", 0)] if prop.get("ts", 0) < len(self.times) else (1.0, [0.0])
        start = starts[0] if starts else 0.0
        return (start + index * tpc) * fps


def _order(rot_seq):
    """Maya rotate order from the rotate ops (outermost first: xyz is written rotateZ, rotateY, rotateX)."""
    applied = "".join(reversed(rot_seq))
    for o in _MAYA_ORDERS:
        if "".join(c for c in o if c in applied) == applied:
            return o
    return "xyz"


def channels(ops, vals):
    """Maya channels from one sample's xform ops: dict t r s ro rp rpt sp spt ra (rotateAxis 3x3 or None), or None
    when the stack is not Maya's (a matrix op: a baked world-space export)."""
    from mathutils import Matrix
    out = {"t": [0.0] * 3, "r": [0.0] * 3, "s": [1.0] * 3, "rp": [0.0] * 3, "rpt": [0.0] * 3,
           "sp": [0.0] * 3, "spt": [0.0] * 3, "ra": None, "sh": [0.0] * 3}
    rot_seq, seen, i = [], set(), 0
    for op in ops:
        typ, hint = op >> 4, op & 0xf
        n = _OP_SIZE.get(typ)
        if n is None:
            return None
        v = list(vals[i:i + n])
        i += n
        if typ == 1:
            key = {0: "t", 1: "sp", 2: "spt", 3: "rp", 4: "rpt"}.get(hint)
            if key in ("rp", "sp") and key in seen:
                continue                    # the inverse pivot
            if key is not None:
                out[key] = v
                seen.add(key)
        elif typ == 0:
            out["s"] = v
        elif typ in (4, 5, 6):
            axis = "xyz"[typ - 4]
            if hint == 0:
                out["r"]["xyz".index(axis)] = v[0]
                rot_seq.append(axis)
            else:                            # rotateAxis (rotateOrientation hint)
                m = Matrix.Rotation(math.radians(v[0]), 3, axis.upper())
                out["ra"] = m if out["ra"] is None else out["ra"] @ m
        elif typ == 2:
            m = Matrix.Rotation(math.radians(v[3]), 3, v[:3])
            out["ra"] = m if out["ra"] is None else out["ra"] @ m
        else:
            if hint == 1 and typ == 3:      # Maya shear (a matrix op, row vectors): xy, xz, yz below the diagonal
                out["sh"] = [v[4], v[8], v[9]]
                continue
            return None
    out["ro"] = _order(rot_seq)
    return out


def xforms(path, fps):
    """{object path ("/a/b"): info} for every Xform of the file: info = {"name", "parent" (path or ""),
    "samples": [(frame, channels)], "locator": (localPosition, localScale) or None}. None when unreadable."""
    try:
        a = Archive(path)
    except (OSError, ValueError, struct.error, IndexError):
        return None
    out = {}

    def walk(ob, parent):
        for c in ob["children"]:
            p = f"{parent}/{c['name']}"
            props = c["props"]
            x = props.get(".xform")
            if x is not None and "Xform" in c["md"]:
                xp = x.get("props", {})
                info = {"name": c["name"], "parent": parent, "samples": [], "locator": None}
                loc = props.get("locator")
                if loc is not None and loc.get("type") == 1:
                    v = a.scalar(loc)
                    if len(v) >= 6:
                        info["locator"] = (v[:3], v[3:6])
                ops_p, vals_p = xp.get(".ops"), xp.get(".vals")
                ops = a.scalar(ops_p) if ops_p is not None and ops_p.get("type") == 1 else []
                if vals_p is not None and vals_p.get("type") == 1:
                    for k in range(max(1, vals_p["n"])):
                        ch = channels(ops, a.scalar(vals_p, k))
                        if ch is None:
                            info["samples"] = None
                            break
                        info["samples"].append((a.frame_of(vals_p, k, fps), ch))
                elif not ops:
                    info["samples"].append((None, channels([], [])))
                else:
                    info["samples"] = None
                out[p] = info
            walk(c, p)
    try:
        walk(a.top, "")
    except (struct.error, IndexError):
        return None
    return out


# --- writing: Maya's xform ops in a Blender-written file -------------------------------------------------------------

_ROT_OP = {"x": 0x40, "y": 0x50, "z": 0x60}         # rotateX / Y / Z, hint 0 (rotate)
_TRANSLATE_OP, _SCALE_OP, _MATRIX_OP = 0x10, 0x00, 0x30
_SP_OP, _RP_OP, _RPT_OP = 0x11, 0x13, 0x14              # translate ops, hint scalePivot / rotatePivot / its translate


def _decompose(vals, order, prev):
    """Translate, rotate (degrees, in ``order``) and scale of a 16-value Alembic matrix (row-major, row vectors), or
    None when T R S doesn't give the matrix back (shear, mirrored)."""
    from mathutils import Matrix
    m = Matrix([vals[0:4], vals[4:8], vals[8:12], vals[12:16]]).transposed()
    if m.to_3x3().determinant() <= 1e-12:
        return None
    loc, quat, scl = m.decompose()
    eul = quat.to_euler(order.upper(), prev) if prev is not None else quat.to_euler(order.upper())
    back = Matrix.LocRotScale(loc, eul, scl)
    tol = 1e-5 * max(1.0, max(abs(x) for x in vals))
    if any(abs(back[r][c] - m[r][c]) > tol for r in range(4) for c in range(4)):
        return None
    return list(loc), eul, list(scl)


_SPT_OP, _SHEAR_OP = 0x12, 0x31                         # scalePivotTranslate; matrix op with the mayaShear hint


def stack_values(st):
    """Ops and values of Maya's full transform stack (AbcExport's order) for ``st`` = dict t, r (degrees, Maya
    order ``ro``), s, rp, rpt, sp, spt, sh (file axes and units)."""
    order = st.get("ro", "xyz")
    rot = [st["r"]["xyz".index(c)] for c in reversed(order)]
    xy, xz, yz = st.get("sh", (0.0, 0.0, 0.0))
    shear = [1.0, 0.0, 0.0, 0.0, xy, 1.0, 0.0, 0.0, xz, yz, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0]
    rp, sp = list(st["rp"]), list(st["sp"])
    ops = ([_TRANSLATE_OP, _RPT_OP, _RP_OP] + [_ROT_OP[c] for c in reversed(order)]
           + [_RP_OP, _SPT_OP, _SP_OP, _SHEAR_OP, _SCALE_OP, _SP_OP])
    vals = (list(st["t"]) + list(st["rpt"]) + rp + rot + [-x for x in rp] + list(st["spt"]) + sp + shear
            + list(st["s"]) + [-x for x in sp])
    return bytes(ops), vals


def maya_xform_ops(path, orders, pivots=None, stacks=None):
    """Blender's Alembic writer stores every transform as one matrix op, so Maya's AbcImport reads rotate order xyz
    and the rotate values of that decomposition. Rewrite, in place, the Xforms named in ``orders`` {name: Maya rotate
    order} whose order isn't xyz as Maya's AbcExport writes them: translate, rotate<outer> .. rotate<inner>, scale
    ops (``channels`` reads the same stack), ``.animChans`` = the indices of the values that change. The new samples / op codes are appended to the file and the property
    groups pointed at them (Ogawa groups hold child offsets); the header's extent is patched in place. Xforms that
    are not a plain matrix stack or don't decompose exactly stay as they are. Returns the number rewritten.

    ``pivots`` {name: (pv, dl)} (file axes and units): transforms without geometry whose kit pivot (object-space
    rotate pivot ``pv``, offset ``dl`` = rotatePivot + rotatePivotTranslate) the writer folded into the matrix
    (T(dl + t) R S, the children carrying T(-pv)). They get Maya's stack translate, rotatePivotTranslate, rotatePivot,
    rotates, rotatePivot inverse, scalePivot, scale, scalePivot inverse (rotate pivot = scale pivot = pv), and their
    child Xforms' matrices take T(pv) back, so AbcImport reads Maya's pivots and the children's own translate.

    ``stacks`` {name: channel dict (``stack_values``)}: static pivot-model transforms (maya_pivots) the export wrote
    with Maya's own matrix and object-space points (file_io_export ``_AbcMayaPivots``): their single matrix op becomes
    Maya's whole stack with its separate pivots and shear."""
    pivots = pivots or {}
    stacks = stacks or {}
    import hashlib
    try:
        a = Archive(path)
    except (OSError, ValueError, struct.error, IndexError):
        return 0
    buf = bytearray(a.b)

    def add_data(payload):
        pos = len(buf)
        buf.extend(struct.pack("<Q", len(payload)))
        buf.extend(payload)
        return pos | DATA

    def sample(payload):
        return add_data(hashlib.md5(payload).digest() + payload)

    def set_extent(prop, extent):
        at = prop["info_at"]
        info = struct.unpack_from("<I", buf, at)[0]
        struct.pack_into("<I", buf, at, (info & ~(0xff << 12)) | ((extent & 0xff) << 12))

    done = 0

    def plain(ob):
        """The Xform's properties when it is the writer's one matrix op (with animChans of the usual layout)."""
        props = ob["props"].get(".xform", {}).get("props", {})
        ops_p, vals_p = props.get(".ops"), props.get(".vals")
        if ops_p is None or vals_p is None or ops_p.get("type") != 1 or vals_p.get("type") != 1:
            return None
        if a.scalar(ops_p) != [_MATRIX_OP] or vals_p.get("pod") != 11 or vals_p.get("extent") != 16:
            return None
        anim = props.get(".animChans")
        if anim is not None and (anim.get("type") != 2 or anim.get("pod") != 5 or anim.get("n") != 1
                                 or len(a.group(anim["pos"])) != 2):
            return None                     # animated value indices of another layout: left as written
        if any(len(a.data(ptr)) != 144 for ptr in a.group(vals_p["pos"])):
            return None                     # 16-byte key + 16 doubles per sample
        return props

    def rewrite(ob, shift=None, pivot=None):
        props = plain(ob)
        if props is None:
            return 0
        ops_p, vals_p, anim = props[".ops"], props[".vals"], props.get(".animChans")
        order = orders.get(ob["name"], "xyz")
        slots = a.group(vals_p["pos"])
        mats = [list(struct.unpack("<16d", a.data(ptr)[16:])) for ptr in slots]

        def shifted_matrices():
            for i, m in enumerate(mats):
                struct.pack_into("<Q", buf, vals_p["pos"] + 8 + 8 * i, sample(struct.pack("<16d", *m)))
            return 1
        if shift is not None:               # the parent's pivot back on this child: T(pv) M (row vectors), written
            for m in mats:                  # as Maya's ops like every Xform under a Maya pivot
                m[12:15] = [m[12 + k] + shift[k] for k in range(3)]
        new_vals, prev = [], None
        for m in mats:
            got = _decompose(m, order, prev)
            if got is None:
                return shifted_matrices() if shift is not None else 0
            loc, eul, scl = got
            prev = eul
            deg = {"xyz"[k]: math.degrees(eul[k]) for k in range(3)}
            rot = [deg[c] for c in reversed(order)]
            if pivot is None:
                new_vals.append(loc + rot + scl)
            else:
                pv, dl = pivot
                t = [loc[k] - dl[k] for k in range(3)]
                rpt = [dl[k] - pv[k] for k in range(3)]
                inv = [-x for x in pv]
                new_vals.append(t + rpt + list(pv) + rot + inv + list(pv) + scl + inv)
        rots = [_ROT_OP[c] for c in reversed(order)]
        if pivot is None:
            ops = bytes([_TRANSLATE_OP] + rots + [_SCALE_OP])
        else:
            ops = bytes([_TRANSLATE_OP, _RPT_OP, _RP_OP] + rots + [_RP_OP, _SP_OP, _SCALE_OP, _SP_OP])
        for i in range(len(a.group(ops_p["pos"]))):
            struct.pack_into("<Q", buf, ops_p["pos"] + 8 + 8 * i, sample(ops))
        for i, v in enumerate(new_vals):
            struct.pack_into("<Q", buf, vals_p["pos"] + 8 + 8 * i, sample(struct.pack("<%dd" % len(v), *v)))
        if anim is not None:                # the indices of the values that change (uint32 array, rank 1)
            moving = [k for k in range(len(new_vals[0]))
                      if any(abs(v[k] - new_vals[0][k]) > 1e-9 for v in new_vals[1:])]
            struct.pack_into("<Q", buf, anim["pos"] + 8, sample(struct.pack("<%dI" % len(moving), *moving)))
        set_extent(ops_p, len(ops))
        set_extent(vals_p, len(new_vals[0]))
        return 2 if pivot is not None else 1

    def write_stack(ob, st):
        """``stacks``: a static transform written as Maya's whole stack (the writer's matrix = the same M)."""
        props = plain(ob)
        if props is None:
            return 0
        ops_p, vals_p, anim = props[".ops"], props[".vals"], props.get(".animChans")
        ops, vals = stack_values(st)
        for i in range(len(a.group(ops_p["pos"]))):
            struct.pack_into("<Q", buf, ops_p["pos"] + 8 + 8 * i, sample(ops))
        for i in range(len(a.group(vals_p["pos"]))):
            struct.pack_into("<Q", buf, vals_p["pos"] + 8 + 8 * i, sample(struct.pack("<%dd" % len(vals), *vals)))
        if anim is not None:
            struct.pack_into("<Q", buf, anim["pos"] + 8, sample(b""))
        set_extent(ops_p, len(ops))
        set_extent(vals_p, len(vals))
        return 1

    def walk(ob, shift=None):
        nonlocal done
        for c in ob["children"]:
            if "Xform" not in c["md"]:
                walk(c)                     # a shape: not a transform child of the pivot's transform
                continue
            if c["name"] in stacks and shift is None:
                done += write_stack(c, stacks[c["name"]]) > 0
                walk(c)
                continue
            pivot = pivots.get(c["name"])
            if pivot is not None and not all(plain(k) is not None for k in c["children"] if "Xform" in k["md"]):
                pivot = None                # a child the pivot can't be taken back from: the writer's matrices
            if pivot is not None and plain(c) is None:
                pivot = None
            got = 0
            if orders.get(c["name"], "xyz") != "xyz" or pivot is not None or shift is not None:
                got = rewrite(c, shift, pivot)
            done += got > 0
            if got != 2:
                pivot = None                # pivot not written (no exact decomposition): the children stay as written
            walk(c, list(pivot[0]) if pivot is not None else None)
    try:
        walk(a.top)
    except (struct.error, IndexError):
        return 0
    if done:
        with open(path, "wb") as fh:
            fh.write(buf)
    return done
