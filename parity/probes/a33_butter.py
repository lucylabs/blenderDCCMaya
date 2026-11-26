"""Identify Maya's Butterworth filterCurve: order, cutoff mapping, padding (p14_butter.out)."""
import json, numpy as np
from scipy import signal
R = {}
for l in open('p14_butter.out'):
    if l[:1].isalpha() and ' {' in l:
        k, j = l.split(' ', 1); R[k] = json.loads(j)
imp = np.zeros(21); imp[10] = 1
def run(x, order, wn, padtype='odd', padlen=None, method='pad'):
    b, a = signal.butter(order, wn)
    return signal.filtfilt(b, a, x, padtype=padtype, padlen=padlen, method=method)
tgt = np.array(R['imp_lin']['v'])
best = []
for order in range(1, 9):
    for wn in np.linspace(0.05, 0.95, 181):
        for pt in ('odd', 'even', 'constant', None):
            for pl in (None, 0, 3, 6, 9, 12, 15, 18, 20):
                try:
                    y = run(imp, order, wn, pt, pl)
                except Exception:
                    continue
                best.append((np.abs(y - tgt).max(), order, round(wn, 4), pt, pl))
best.sort(key=lambda r: r[0])
for r in best[:10]: print(r)
print('--- FFT magnitude hypothesis')
def fftfilt(x, fc, rate, n, pad='none'):
    x = np.asarray(x, float); N0 = len(x)
    line = x[0] + (x[-1] - x[0]) * np.arange(N0) / (N0 - 1)
    d = x - line
    if pad == 'mirror': d = np.concatenate([d, -d[::-1][1:-1]])
    if pad == 'even': d = np.concatenate([d, d[::-1][1:-1]])
    if pad == 'zero2': d = np.concatenate([d, np.zeros(N0)])
    N = len(d)
    f = np.fft.fftfreq(N, 1.0 / rate)
    H = 1 / np.sqrt(1 + (np.abs(f) / fc) ** (2 * n))
    y = np.real(np.fft.ifft(np.fft.fft(d) * H))[:N0]
    return y + line
res = []
for n in range(1, 13):
    for pad in ('none', 'mirror', 'even', 'zero2'):
        for p2 in (False, True):
            y = fftfilt(imp, 7, 24, n, pad)
            if p2:
                b = 1 / (1 + (np.abs(np.fft.fftfreq(21, 1/24)) / 7) ** (2 * n))
                y = np.real(np.fft.ifft(np.fft.fft(imp) * b))
            res.append((np.abs(y - tgt).max(), n, pad, p2))
res.sort(key=lambda r: r[0])
for r in res[:6]: print(r)
