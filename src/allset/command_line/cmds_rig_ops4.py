# SPDX-License-Identifier: GPL-3.0-or-later
"""maya.cmds look-alike: rig runtime commands and commands of parity batch 9.

- Runtime commands (Maya registers them as commands, so ``cmds.X()`` and the MEL line ``X`` both run them):
  Skeleton > Joint Labelling ``ShowAllLabels`` / ``HideAllLabels`` / ``ToggleSelectedLabels``
  (operators/joint_labels.py) and Constrain > ``SetRestPosition`` (operators/constrain_modify.py), on the current
  selection like the menu items; ``LabelBasedOnJointNames`` / ``RenameJointsFromLabels`` change nothing when run as
  commands (Maya 2027: they act on "the current joint", which a script's selection doesn't make).
- Constraint node ``restTranslate`` / ``restRotate`` (and their X / Y / Z): the constrained object's own channels,
  which are what it shows at constraint weight 0 (the kit's rest position, ``constrain_modify.set_rest``); setAttr
  writes them. Read by cmds_rig's getAttr / setAttr on a constraint node.
- ``controller`` = Control > Tag As Controller / Parent Controller (operators/controllers.py) on objects and joints:
  ``-p`` parents (child, then parent; the parent is selected after, like Maya), ``-u`` unparents, ``-q -parent``
  gives the parent's tag node ``<parent>_tag``, ``-q -children`` the child controls, ``-q -isController`` /
  ``-q -allControllers``; without ``-q`` those two return nothing (Maya).
- ``character`` subcharacter sets: a character set given to ``-add`` / ``-addElement`` / ``-forceElement`` becomes a
  subcharacter of the named set, ``-remove`` takes it out, and character sets given when a set is created become its
  subcharacters (Key > Create Subcharacter Set; operators/character_sets.py parent table). Everything else goes on
  to cmds_anim_ops2.character.
"""

import bpy

from . import cmds_shim as _shim
from .cmds_shim import _Flags, _flatten, _view_layer


# --- runtime commands ------------------------------------------------------------------------------------------------

def _run(opid, **props):
    mod, name = opid.split(".")
    getattr(getattr(bpy.ops, mod), name)(**props)
    _view_layer()


def LabelBasedOnJointNames(*args, **kwargs):
    """Skeleton > Joint Labelling > Label Based on Joint Names, run as a command: Maya's documented scope is "the
    current joint", which a script's selection doesn't make, so Maya 2027 (mayapy and GUI, parity 1156) leaves every
    label as it is. Same here; the menu item (``allset.label_from_joint_names``) labels the selected joints."""
    _Flags("LabelBasedOnJointNames", kwargs).done()
    return None


def RenameJointsFromLabels(*args, **kwargs):
    """Skeleton > Joint Labelling > Rename Joints From Labels, run as a command: like LabelBasedOnJointNames it acts
    on Maya's "current joint" only, so a script's selection is left with its names (Maya 2027, parity 1157); the
    menu item (``allset.rename_joints_from_labels``) renames the selected joints."""
    _Flags("RenameJointsFromLabels", kwargs).done()
    return None


def ShowAllLabels(*args, **kwargs):
    """Skeleton > Joint Labelling > Show All Labels."""
    _Flags("ShowAllLabels", kwargs).done()
    _run("allset.joint_label_show_all", show=True)


def HideAllLabels(*args, **kwargs):
    """Skeleton > Joint Labelling > Hide All Labels."""
    _Flags("HideAllLabels", kwargs).done()
    _run("allset.joint_label_show_all", show=False)


def ToggleSelectedLabels(*args, **kwargs):
    """Skeleton > Joint Labelling > Toggle Selected Labels."""
    _Flags("ToggleSelectedLabels", kwargs).done()
    _run("allset.joint_label_toggle")


def SetRestPosition(*args, **kwargs):
    """Constrain > Set Rest Position on the selected constrained objects."""
    _Flags("SetRestPosition", kwargs).done()
    _run("allset.set_constraint_rest")


# --- constraint rest attributes ----------------------------------------------------------------------------------------

_REST = {"restTranslate": ("t", "translate", None), "restRotate": ("r", "rotate", None)}
for _i, _a in enumerate("XYZ"):
    _REST["restTranslate" + _a] = ("t", "translate" + _a, _i)
    _REST["restRotate" + _a] = ("r", "rotate" + _a, _i)
del _i, _a


def rest_plug(owner, entry, name):
    """The owner's own plug behind a constraint node's rest attribute ``name``, else None (no such attribute on this
    constraint type: point has restTranslate, orient / aim / normal / tangent restRotate, parent both)."""
    from .cmds_rig_common import CHANNELS
    hit = _REST.get(name)
    if hit is None or entry.get("type") == "scaleConstraint" or hit[0] not in CHANNELS.get(entry.get("type"), ""):
        return None
    return f"{owner.name}.{hit[1]}"


def rest_get(get_fn, owner, entry, name):
    """getAttr <node>.restTranslate etc.: the owner's own channels (``get_fn`` = the shim's getAttr without the
    constraint result); NotImplemented when ``name`` isn't a rest attribute of this node."""
    plug = rest_plug(owner, entry, name)
    if plug is None:
        return NotImplemented
    return get_fn(plug)


def rest_set(set_fn, owner, entry, name, values):
    plug = rest_plug(owner, entry, name)
    if plug is None:
        return NotImplemented
    set_fn(plug, *values)
    _view_layer()
    return None


# --- controller ----------------------------------------------------------------------------------------------------------

def _ctl():
    from ..operators import controllers
    return controllers


def _node(name):
    """The tag holder of a control / tag name: an object or a joint's data bone (``<node>_tag`` = the node)."""
    short = str(name).rsplit("|", 1)[-1]
    for cand in (short, short[:-len("_tag")] if short.endswith("_tag") else None):
        if not cand:
            continue
        ob = bpy.data.objects.get(cand)
        if ob is not None:
            return ob
        from .cmds_rig_common import find_joint
        hit = find_joint(cand)
        if hit is not None:
            return hit[1]
    raise ValueError(f"No object matches name: {name}")


def _parent_of(node):
    from ..operators.joint_pick_walk import CONTROLLER_PARENT
    name = node.get(CONTROLLER_PARENT)
    if not name:
        return None
    if isinstance(node, bpy.types.Bone):
        return node.id_data.bones.get(name)
    return bpy.data.objects.get(name)


def _all_tagged():
    from ..operators.joint_pick_walk import CONTROLLER
    out = [o for o in bpy.data.objects if o.get(CONTROLLER)]
    from .cmds_rig_common import _skeletons
    for arm in _skeletons():
        out += [b for b in arm.data.bones if b.get(CONTROLLER)]
    return out


def controller(*args, **kwargs):
    """``controller nodes`` tags them; ``controller child parent -p`` parents; ``-u`` unparents; ``-q`` -parent /
    -children / -isController / -allControllers."""
    f = _Flags("controller", kwargs)
    query = f.get("query", "q", False)
    parent = f.get("parent", "p", False)
    unparent = f.get("unparent", "u", False)
    children = f.get("children", "c", False)
    is_ctl = f.get("isController", "ic", False)
    all_ctl = f.get("allControllers", "ac", False)
    f.get("edit", "e", False)
    f.done()
    from ..operators.joint_pick_walk import CONTROLLER, CONTROLLER_PARENT
    ctl = _ctl()
    names = [str(n) for n in _flatten(args)]
    if not names and not all_ctl:
        names = [o.name for o in _shim._selection()]
    if query:
        if all_ctl:
            return [n.name + ctl.TAG_SUFFIX for n in _all_tagged()] or None
        node = _node(names[0])
        if is_ctl:
            return bool(node.get(CONTROLLER))
        if parent:
            p = _parent_of(node)
            return p.name + ctl.TAG_SUFFIX if p is not None else None
        if children:
            if isinstance(node, bpy.types.Bone):
                kids = [b for b in node.id_data.bones if b.get(CONTROLLER_PARENT) == node.name]
            else:
                kids = [o for o in bpy.data.objects if o.get(CONTROLLER_PARENT) == node.name]
            return [k.name for k in kids] or None
        return node.name + ctl.TAG_SUFFIX if node.get(CONTROLLER) else None
    if is_ctl or all_ctl:
        return None                      # Maya: these flags answer only in query mode
    nodes = [_node(n) for n in names]
    if not nodes:
        raise RuntimeError("controller: select the controls to tag.")
    if parent:
        if len(nodes) < 2:
            raise RuntimeError("controller: give the child controls, then the parent control.")
        lead, kids = nodes[-1], nodes[:-1]
        if isinstance(lead, bpy.types.Bone):
            ctl.parent_controllers(lead, [k for k in kids if isinstance(k, bpy.types.Bone)])
        else:
            ctl.parent_object_controllers(lead, [k for k in kids if isinstance(k, bpy.types.Object)])
            _shim._select_only([lead])
        return None
    if unparent:
        for n in nodes:
            if CONTROLLER_PARENT in n.keys():
                del n[CONTROLLER_PARENT]
        return None
    ctl.tag(nodes)
    return None


# --- character: subcharacter sets ------------------------------------------------------------------------------------

_base_character = None          # cmds_anim_ops2.character (set by _extend_shim)


def _cs():
    from ..operators import character_sets
    return character_sets


def _char(name):
    if not isinstance(name, str) or bpy.data.objects.get(name.rsplit("|", 1)[-1]) is not None:
        return None
    return _cs().find(bpy.context.scene, name)


def _would_loop(scene, child, parent):
    """True when ``parent`` is ``child`` or below it."""
    cs = _cs()
    cur, seen = parent, set()
    while cur is not None and cur not in seen:
        if cur == child:
            return True
        seen.add(cur)
        cur = cs.parents(scene).get(cur)
    return False


def _adopt(scene, subs, parent):
    cs = _cs()
    for s in subs:
        if _would_loop(scene, s, parent):
            raise RuntimeError(f"character: '{s}' can't be a subcharacter of '{parent}' (it is above it)")
        cs._set_parent(scene, s, parent)


def character(*args, **kwargs):
    """Subcharacter handling around cmds_anim_ops2.character (see the module notes)."""
    names = [str(n) for n in _flatten(args)]
    subs = [n for n in names if _char(n) is not None]
    if not subs or kwargs.get("query") or kwargs.get("q"):
        return _base_character(*args, **kwargs)
    rest = [n for n in names if n not in subs]
    scene = bpy.context.scene
    cs = _cs()
    add = next((kwargs[k] for k in ("add", "addElement", "ae", "forceElement", "fe") if kwargs.get(k)), None)
    remove = next((kwargs[k] for k in ("remove", "rm") if kwargs.get(k)), None)
    target = add if add is not None else remove
    if target is not None:
        ks = _char(str(target))
        if ks is None:
            raise RuntimeError(f"character: No character set named '{target}'")
        if add is not None:
            _adopt(scene, subs, ks.bl_label)
        else:
            for s in subs:
                if cs.parents(scene).get(s) == ks.bl_label:
                    cs._set_parent(scene, s, None)
        if rest:
            _base_character(*rest, **kwargs)
        return ks.bl_label
    # create: the character sets given become subcharacters of the new one
    f = _Flags("character", dict(kwargs))
    name = f.get("name", "n", "")
    if rest:
        label = _base_character(*rest, **kwargs)
        ks = cs.find(scene, label)
    else:
        for flag in ("excludeTranslate", "et", "excludeRotate", "er", "excludeScale", "es", "excludeVisibility", "ev",
                     "excludeDynamic", "ed", "empty", "em"):
            f.get(flag, flag, None)
        f.done()
        ks = cs.new_character(scene, "character", [], name)
        cs.set_current(scene, ks)
    _adopt(scene, subs, ks.bl_label)
    return ks.bl_label


def _extend_shim():
    """Wrap the character command registered before this module (cmds_anim_ops2)."""
    global _base_character
    if _base_character is None:
        from . import cmds_anim_ops2
        _base_character = cmds_anim_ops2.character


__all__ = ["LabelBasedOnJointNames", "RenameJointsFromLabels", "ShowAllLabels", "HideAllLabels",
           "ToggleSelectedLabels", "SetRestPosition", "controller", "character"]
