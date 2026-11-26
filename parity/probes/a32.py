import numpy as np
exec(open('a28.py').read().split('for sv in')[0])
exec(open('a27.py').read().split('Pin, ri =')[0].replace("R = load('p09_rsurf.out')", ""))
np.set_printoptions(precision=4, suppress=True, linewidth=160)
Am = A(4)   # 4 x 8 Maya (out periodic CV x in periodic CV), cylinder y
B8p, B4p = per_basis(8), per_basis(4)
B8o = open_basis(np.arange(1, 8) / 8); B4o = open_basis(np.arange(1, 4) / 4)
Conv = T(B8o, B8p)            # 11 x 8
Aop = np.linalg.pinv(T(B8o, B4o)) @ Conv   # 7 x 8 open rebuild
C = Am @ np.linalg.pinv(Aop); print('resid', np.abs(C @ Aop - Am).max()); print(C)
