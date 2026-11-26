exec(open('a30.py').read().split("L = np.load")[0])
R.update(load('p12_rsurf2.out'))
def A_gen(p_in, inner_in, d, s, P, extra=0):
    inner_out = list(np.arange(1, s) / s); m = {}
    for p, inn in ((p_in, inner_in), (d, inner_out)):
        for k in inn:
            k = round(k, 12); m[k] = max(m.get(k, 0), P - p + extra)
    m = {k: min(v, P) for k, v in m.items()}
    Uc = clamped(sorted(m), P, m); Bc = basis(Uc, P)
    Ti = np.linalg.lstsq(Bc, basis(clamped(inner_in, p_in), p_in), rcond=None)[0]
    To = np.linalg.lstsq(Bc, basis(clamped(inner_out, d), d), rcond=None)[0]
    return np.linalg.pinv(To) @ Ti
ri, ro = R['u_d2s3_in'], R['u_d2s3']; P3 = np.array(ri['cvs']).reshape(ri['nu'], ri['nv'], 3); tgt = np.array(ro['cvs']).reshape(ro['nu'], ro['nv'], 3)
print(ro['ku'])
for P in (3, 4, 5, 6):
    for extra in (0, 1, 2):
        try:
            A_ = A_gen(3, [1/3, 2/3], 2, 3, P, extra); X = np.einsum('ai,ijc->ajc', A_, P3); print(P, extra, np.abs(X - tgt).max())
        except Exception as e: print(P, extra, 'err', e)
def A_bez(p_in, inner_in, d, s):
    P = max(p_in, d); inner_out = list(np.arange(1, s) / s)
    ks = sorted({round(k, 12) for k in list(inner_in) + inner_out}); m = {k: P for k in ks}
    Bc = basis(clamped(ks, P, m), P)
    Ti = np.linalg.lstsq(Bc, basis(clamped(inner_in, p_in), p_in), rcond=None)[0]
    To = np.linalg.lstsq(Bc, basis(clamped(inner_out, d), d), rcond=None)[0]
    return np.linalg.pinv(To) @ Ti
R.update(load('p09_rsurf.out'))
for tag, su, du in (('u_d2s3', 3, 2), ('u_d1s6', 6, 1), ('u_d1s3', 3, 1), ('pl_u', 2, 3), ('pl_u4', 4, 3)):
    ri, ro = R[tag + '_in'], R[tag]; P3 = np.array(ri['cvs']).reshape(ri['nu'], ri['nv'], 3); tgt = np.array(ro['cvs']).reshape(ro['nu'], ro['nv'], 3)
    print(tag, 'bezier', np.abs(np.einsum('ai,ijc->ajc', A_bez(3, [1/3, 2/3], du, su), P3) - tgt).max(),
          'union', np.abs(np.einsum('ai,ijc->ajc', A_line(3, [1/3, 2/3], du, su), P3) - tgt).max())
R2 = load('p10_rsurf_imp.out')
