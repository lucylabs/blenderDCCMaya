"""Maya butterworth: 4th-order Butterworth, poles mapped z = exp(s T) (a33 Prony on p14 imp_long). Find zeros."""
import json, numpy as np
from scipy import signal
R = {}
for l in open('p14_butter.out'):
    if l[:1].isalpha() and ' {' in l:
        k, j = l.split(' ', 1); R[k] = json.loads(j)
def poles(fc, fs, n=4):
    wc = 2 * np.pi * fc / fs
    s = [wc * np.exp(1j * np.pi * (2 * k + n + 1) / (2 * n)) for k in range(n)]
    return np.array(s)
def cands(fc, fs):
    s = poles(fc, fs); z = np.exp(s)
    a = np.real(np.poly(z))
    out = {}
    out['allpole'] = (np.array([a.sum()]), a)
    for m in range(1, 5):
        b = np.real(np.poly([-1] * m)); b = b * a.sum() / b.sum()
        out['zeros-1x%d' % m] = (b, a)
    # impulse invariance
    wc = 2 * np.pi * fc / fs
    num = np.array([wc ** 4]); den = np.real(np.poly(s))
    r, p, k = signal.residue(num, den)
    bz, az = signal.invresz(r, np.exp(p), [])
    bz = np.real(bz); az = np.real(az); bz = bz * az.sum() / bz.sum()
    out['impinv'] = (bz, az)
    return out
h = np.array(R['imp_long']['v'])
x = np.zeros(61); x[30] = 1
for name, (b, a) in cands(7, 24).items():
    y = signal.filtfilt(b, a, x, padlen=0)
    print(name, np.abs(y - h)[10:51].max(), np.round(y[30:36], 6))
print('maya', h[30:36])
print('--- B(z)B(1/z) = h * a * a_rev')
s = poles(7, 24); a = np.real(np.poly(np.exp(s)))
c = np.convolve(np.convolve(h, a), a[::-1])
print(np.round(c[20:50], 6))
cc = c[31:38]  # lags -3..3 centred at index 34? find centre
ci = int(np.argmax(c)); cc = c[ci - 3: ci + 4]; print('centre', ci, cc)
rts = np.roots(cc); print('roots', rts)
inside = [r for r in rts if abs(r) < 1]; outside = [r for r in rts if abs(r) >= 1]
for zs in (inside, outside):
    b = np.real(np.poly(zs)); b = b * a.sum() / b.sum(); print('b', b, 'zeros', zs)
bi, ai = cands(7, 24)['impinv']; print('impinv b', bi, np.roots(bi))
print('--- cont2discrete methods')
wc = 2 * np.pi * 7 / 24
num, den = signal.butter(4, wc, analog=True)
for m in ('zoh', 'foh', 'impulse', 'bilinear', 'euler', 'backward_diff'):
    try:
        bd, ad, _ = signal.cont2discrete((num, den), 1.0, method=m)
        bd = np.ravel(bd); print(m, np.round(bd / bd.sum() * a.sum(), 6), np.round(np.roots(np.trim_zeros(bd, 'f')), 4), np.round(np.roots(ad), 4))
    except Exception as e: print(m, e)
