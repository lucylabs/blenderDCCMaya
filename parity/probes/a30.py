import numpy as np, sys
sys.argv = ['x']
exec(open('a29.py').read().split("ri, ro = R['pl666_in']")[0])
L = np.load('kron_L.npy')
A = A_line(3, [1/3, 2/3], 3, 2)
K = np.einsum('ai,bj->abij', A, A)
D = L - K
M = D.transpose(0, 2, 1, 3).reshape(30, 30); u, s, vt = np.linalg.svd(M); print('D sv', np.round(s[:4], 6))
np.set_printoptions(precision=4, suppress=True, linewidth=160)
print(np.round(u[:, 0].reshape(5, 6) * np.sqrt(s[0]), 4)); print(np.round(vt[0].reshape(5, 6) * np.sqrt(s[0]), 4))
print('corner response', np.round(L[:, :, 0, 0], 4))
print('kron corner', np.round(K[:, :, 0, 0], 4))
def A_fixed(p_in, inner_in, d, s):
    inner_out = list(np.arange(1, s) / s)
    Uc, P = common(p_in, inner_in, d, inner_out); Bc = basis(Uc, P)
    Ti = np.linalg.lstsq(Bc, basis(clamped(inner_in, p_in), p_in), rcond=None)[0]
    To = np.linalg.lstsq(Bc, basis(clamped(inner_out, d), d), rcond=None)[0]
    n_in, n_out = Ti.shape[1], To.shape[1]
    F = np.zeros((n_out, n_in)); F[0, 0] = 1; F[-1, -1] = 1
    # free interior: To[:,1:-1] X = Ti P - To[:,0] P0 - To[:,-1] Pn
    rhs = Ti.copy(); rhs[:, 0] -= To[:, 0]; rhs[:, -1] -= To[:, -1]
    F[1:-1] = np.linalg.pinv(To[:, 1:-1]) @ rhs
    return F
F = A_fixed(3, [1/3, 2/3], 3, 2); print('F col0', np.round(F[:, 0], 4))
Au = A; Av = A
Lp = np.einsum('ai,bj->abij', Au, Av)
for b in (0, 4):
    Lp[:, b] = 0
    Lp[:, b, :, 0 if b == 0 else 5] = F
print('L model err', np.abs(Lp - L).max())
E = np.abs(Lp - L); idx = np.unravel_index(np.argsort(E.ravel())[-6:], E.shape); print([tuple(int(x) for x in t) for t in zip(*idx)])
print(np.round(L[:, :, 2, 2], 4)); print(np.round(Lp[:, :, 2, 2], 4))
def mats(p_in, inner_in, d, s):
    inner_out = list(np.arange(1, s) / s)
    Uc, P = common(p_in, inner_in, d, inner_out); Bc = basis(Uc, P)
    Ti = np.linalg.lstsq(Bc, basis(clamped(inner_in, p_in), p_in), rcond=None)[0]
    To = np.linalg.lstsq(Bc, basis(clamped(inner_out, d), d), rcond=None)[0]
    return Ti, To
Ti, To = mats(3, [1/3, 2/3], 3, 2)
def model(P):   # P (6,6) scalar field
    V = P @ Av.T                      # v-rebuilt: (6 in-u, 5 out-v)
    out = Au @ V                      # (5,5)
    for b, j in ((0, 0), (4, 5)):
        c0, cn = P[0, j], P[-1, j]
        rhs = Ti @ V[:, b] - To[:, 0] * c0 - To[:, -1] * cn
        out[1:-1, b] = np.linalg.pinv(To[:, 1:-1]) @ rhs; out[0, b] = c0; out[-1, b] = cn
    return out
err = 0
for i in range(6):
    for j in range(6):
        P = np.zeros((6, 6)); P[i, j] = 1; err = max(err, np.abs(model(P) - L[:, :, i, j]).max())
print('model2 err', err)
def model_g(P3, su, du, sv, dv, inner=(1/3, 2/3), p=3):
    Au_, Av_ = A_line(p, list(inner), du, su), A_line(p, list(inner), dv, sv)
    Ti_, To_ = mats(p, list(inner), du, su)
    V = np.einsum('bj,ijc->ibc', Av_, P3); out = np.einsum('ai,ibc->abc', Au_, V)
    nb = out.shape[1]
    for b, j in ((0, 0), (nb - 1, P3.shape[1] - 1)):
        c0, cn = P3[0, j], P3[-1, j]
        rhs = Ti_ @ V[:, b] - np.outer(To_[:, 0], c0) - np.outer(To_[:, -1], cn)
        out[1:-1, b] = np.linalg.pinv(To_[:, 1:-1]) @ rhs; out[0, b] = c0; out[-1, b] = cn
    return out
R.update(load('p12_rsurf2.out'))
for tag, su, du, sv, dv in (('pl666', 6, 1, 3, 1), ('pl_uv', 2, 3, 2, 3), ('u_d1s6_v_d1s3', 6, 1, 3, 1)):
    ri, ro = R[tag + '_in'], R[tag]; P3 = np.array(ri['cvs']).reshape(ri['nu'], ri['nv'], 3)
    print(tag, np.abs(model_g(P3, su, du, sv, dv) - np.array(ro['cvs']).reshape(ro['nu'], ro['nv'], 3)).max())
