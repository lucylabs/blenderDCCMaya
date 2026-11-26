"""Check the Boolean order rules on the Maya goldens: faces sorted by key = sum(x+y+z) * n / 16 (float bits order),
each face starting at its lexicographically smallest vertex, vertices / edges numbered by first appearance."""
import json, struct, sys
def bits(x):
    return struct.unpack('<Q', struct.pack('<d', x))[0]
def check(name):
    g = json.load(open('../golden/%s.json' % name))
    for shp, m in g['meshes'].items():
        pts, faces = m['points'], m['face_vertices']
        keys = [sum(sum(pts[v]) for v in f) * len(f) / 16.0 for f in faces]
        bad = [i for i in range(1, len(keys)) if bits(keys[i]) < bits(keys[i - 1])]
        lex = [i for i, f in enumerate(faces) if min(f, key=lambda v: tuple(pts[v])) != f[0]]
        seen = []
        for f in faces:
            for v in f:
                if v not in seen:
                    seen.append(v)
        vfirst = seen == list(range(len(pts)))
        es = []
        for f in faces:
            for i in range(len(f)):
                e = tuple(sorted((f[i], f[(i + 1) % len(f)])))
                if e not in es:
                    es.append(e)
        efirst = es == [tuple(sorted(e)) for e in m['edge_vertices']]
        print(name, shp, 'faces', len(faces), 'unsorted at', bad, ['%.5f' % keys[i] for i in bad][:5], 'lexstart-viol', lex[:8],
              'vfirst', vfirst, 'efirst', efirst)
        if '-v' in sys.argv:
            for i, f in enumerate(faces):
                print('   ', i, len(f), '%.6f' % keys[i], [pts[v] for v in f][:1])
for n in ('58_boolean_union', '59_boolean_difference', '60_boolean_intersection', '427_wf_door_boolean',
          '1137_me_bool_slice', '1140_me_bool_split_edges'):
    check(n)
