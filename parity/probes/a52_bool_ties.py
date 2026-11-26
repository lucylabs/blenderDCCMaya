"""Maya Boolean face order: the faces of each equal-key group in the cube goldens (loops from the lexmin corner)."""
import json
from collections import defaultdict
for n in ('58_boolean_union', '59_boolean_difference', '60_boolean_intersection'):
    g = json.load(open('../golden/%s.json' % n))
    m = list(g['meshes'].values())[0]; pts = m['points']; faces = m['face_vertices']
    groups = defaultdict(list)
    for i, f in enumerate(faces):
        groups[round(sum(sum(pts[v]) for v in f) * len(f) / 16.0, 9)].append(i)
    print(n)
    for k, fs in groups.items():
        if len(fs) > 1:
            for i in fs:
                print('  key %.4f face %d loop %s' % (k, i, [tuple(pts[v]) for v in faces[i]]))
