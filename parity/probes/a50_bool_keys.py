"""Maya Boolean face order: the out-of-order neighbours under the centroid-sum float-bits key (p33)."""
import json, sys
from a49_bool_keys import feats, fbits
for line in open('p33_bool_keys.out'):
    tag, j = line.split(' ', 1)
    d = json.loads(j)
    F = [feats(d['pts'], f) for f in d['faces']]
    ks = [sum(x['c']) for x in F]
    print(tag, ' '.join('%d:%.4f%s' % (i, k, '!' if i and fbits(k) < fbits(ks[i - 1]) else '') for i, k in enumerate(ks)))
