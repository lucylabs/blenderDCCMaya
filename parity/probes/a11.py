from a10 import *
def scan(tag, c, M=range(4, 400)):
    r = R[tag]; p = r['deg']; U = full(r['knots'], p); U = U/U[-1]; tgt = np.array(r['cvs'])
    d1 = c.derivative(); a, b = c.t[c.k], c.t[-c.k-1]; T0 = d1(a)/np.linalg.norm(d1(a)); T1 = d1(b)/np.linalg.norm(d1(b))
    out = []
    for m in M:
        prm = np.linspace(0, 1, m); Q = c(at_arclen(c, prm))
        X = fit_tan(Q, prm, U, p, T0, T1); out.append((round(np.abs(X-tgt).max(), 8), m))
    out.sort(); print(tag, out[:4])
for t in ('Z_s2', 'Z_d3_s1', 'Z_d3_s2', 'Z_d2_s1', 'Z_d3_s3', 'Z_d3_s4', 'Z_s3'): scan(t, Zc)
