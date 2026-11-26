"""Hypothesis: Maya filters the continuous key curve with the analog 4th-order Butterworth forwards and backwards
(zero phase), then samples at samplingRate. Response = autocorrelation of g convolved with the curve (p14)."""
import json, numpy as np
from scipy import signal
R = {}
for l in open('p14_butter.out'):
    if l[:1].isalpha() and ' {' in l:
        k, j = l.split(' ', 1); R[k] = json.loads(j)
def acorr(fc_per_frame, n=4):
    wc = 2 * np.pi * fc_per_frame
    num, den = signal.butter(n, wc, analog=True)
    r, p, k = signal.residue(num, den)
    def Rf(tau):
        tau = np.abs(tau)[..., None, None]
        return np.real(np.sum(r[:, None] * r[None, :] * np.exp(p[None, :] * tau) / (-(p[:, None] + p[None, :])), axis=(-1, -2)))
    return Rf
Rf = acorr(7 / 24)
du = 1e-3
u = np.arange(-1, 1 + du / 2, du); tri = 1 - np.abs(u)
for name, ctr, N in (('imp_long', 30, 61), ('imp_lin', 10, 21)):
    h = np.array(R[name]['v'])
    y = np.array([np.sum(Rf(n - (ctr + u)) * tri) * du for n in range(N)])
    print(name, 'max err (mid)', np.abs(y - h)[ctr - 8: ctr + 9].max(), np.round(y[ctr:ctr + 6], 6), 'R0', Rf(np.array(0.0)))
print('--- oversampled digital filtfilt')
h = np.array(R['imp_long']['v'])
for M in (1, 2, 3, 4, 5, 8, 10, 16, 20, 24, 32, 100):
    t = np.arange(0, 60 * M + 1) / M
    x = np.interp(t, np.arange(61), np.r_[np.zeros(30), 1, np.zeros(30)])
    for kind in ('bilinear', 'zoh', 'impulse'):
        if kind == 'bilinear':
            b, a = signal.butter(4, 7 / 24 * 2 / M)
        else:
            num, den = signal.butter(4, 2 * np.pi * 7 / 24, analog=True)
            b, a, _ = signal.cont2discrete((num, den), 1.0 / M, method=kind); b = np.ravel(b); b = b * a.sum() / b.sum()
        y = signal.filtfilt(b, a, x, padlen=0)[::M]
        print(M, kind, np.abs(y - h)[22:39].max())
