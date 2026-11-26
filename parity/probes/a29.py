from ana import *
R = load('p09_rsurf.out')
t = np.linspace(0, 1, 6001)
def basis(U, p):
    n = len(U) - p - 1; B = np.zeros((len(t), n))
    for j in range(n):
        c = np.zeros(n); c[j] = 1; B[:, j] = BSpline(U, c, p, extrapolate=False)(t)
    B = np.nan_to_num(B); B[-1] = 0; B[-1, -1] = 1; return B
def clamped(inner, p, mult=None):
    ks = []
    for k in inner: ks += [k] * (mult or {}).get(k, 1)
    return np.r_[[0.0] * (p + 1), ks, [1.0] * (p + 1)]
def common(p1, in1, p2, in2):
    P = max(p1, p2); m = {}
    for p, inn in ((p1, in1), (p2, in2)):
        for k in inn:
            k = round(k, 12); m[k] = max(m.get(k, 0), P - p + 1)
    return clamped(sorted(m), P, m), P
def A_line(p_in, inner_in, d, s):
    inner_out = list(np.arange(1, s) / s)
    Uc, P = common(p_in, inner_in, d, inner_out)
    Bc = basis(Uc, P)
    Ti = np.linalg.lstsq(Bc, basis(clamped(inner_in, p_in), p_in), rcond=None)[0]
    To = np.linalg.lstsq(Bc, basis(clamped(inner_out, d), d), rcond=None)[0]
    return np.linalg.pinv(To) @ Ti
ri, ro = R['pl666_in'], R['pl666']
Pin = np.array(ri['cvs']).reshape(ri['nu'], ri['nv'], 3)
Au = A_line(3, [1/3, 2/3], 1, 6); Av = A_line(3, [1/3, 2/3], 1, 3)
X = np.einsum('iu,uvc->ivc', Au, Pin); X = np.einsum('jv,ivc->ijc', Av, X)
print('666 err', np.abs(X - np.array(ro['cvs']).reshape(ro['nu'], ro['nv'], 3)).max())
for tag, su, sv, dr in (('pl_u', 2, 3, 0), ('pl_v', 3, 2, 1), ('pl_uv', 2, 2, 2), ('pl_u4', 4, 3, 0)):
    ri, ro = R[tag + '_in'], R[tag]; Pin = np.array(ri['cvs']).reshape(ri['nu'], ri['nv'], 3)
    X = Pin
    if dr in (0, 2): X = np.einsum('iu,uvc->ivc', A_line(3, [1/3, 2/3], 3, su), X)
    if dr in (1, 2): X = np.einsum('jv,ivc->ijc', A_line(3, [1/3, 2/3], 3, sv), X)
    print(tag, np.abs(X - np.array(ro['cvs']).reshape(ro['nu'], ro['nv'], 3)).max())
R.update(load('p12_rsurf2.out'))
def chk(tag, su, du, sv, dv, dr):
    ri, ro = R[tag + '_in'], R[tag]; X = np.array(ri['cvs']).reshape(ri['nu'], ri['nv'], 3)
    if dr in (0, 2): X = np.einsum('iu,uvc->ivc', A_line(3, [1/3, 2/3], du, su), X)
    if dr in (1, 2): X = np.einsum('jv,ivc->ijc', A_line(3, [1/3, 2/3], dv, sv), X)
    print(tag, np.abs(X - np.array(ro['cvs']).reshape(ro['nu'], ro['nv'], 3)).max())
chk('uv_u2v3', 2, 3, 3, 3, 2); chk('uv_u3v2', 3, 3, 2, 3, 2); chk('u_d1s6', 6, 1, 3, 3, 0); chk('u_d1s3', 3, 1, 3, 3, 0); chk('u_d2s3', 3, 2, 3, 3, 0)
