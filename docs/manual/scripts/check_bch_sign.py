#!/usr/bin/env python3
"""Effect of the sign of the complex BCH propagator (commutp2.cpp:449-457).

The complex non-tiled path computes dP_n = (+i/n)[Omega, dP_{n-1}], i.e.
P(t+dt) = exp(+i Omega) P exp(-i Omega), while the real path and the GPU tiled
path compute exp(-i Omega) P exp(+i Omega).  This toy model propagates a pair of
k points (k, -k) related by time reversal, H_{-k} = conj(H_k) and
M_{-k} = -conj(M_k), after a velocity-gauge kick kappa*M during the first step,
and compares the k-summed current Tr[P M] for both signs.
Usage:  python3 check_bch_sign.py
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(1)
n = 6
def herm(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return 0.5 * (a + a.conj().T)

e = np.sort(rng.uniform(0, 1.5, n))
U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
Hk = U @ np.diag(e) @ U.conj().T            # complex ground-state Hamiltonian at k
Mk = herm(n)                                # velocity matrix at k
P0k = U @ np.diag([1.0, 1.0, 0, 0, 0, 0]) @ U.conj().T
pairs = [(Hk, Mk, P0k), (Hk.conj(), -Mk.conj(), P0k.conj())]   # k and -k

def run(kappa, sign, dt=0.2, nsteps=400):
    J = np.zeros(nsteps)
    for H, M, P0 in pairs:
        P = P0.copy()
        for s in range(nsteps):
            Om = dt * H + (0.5 * dt * kappa * M if s == 0 else 0)
            Ux = expm(-1j * sign * Om)
            P = Ux @ P @ Ux.conj().T
            J[s] += np.trace(P @ M).real
    return J

for kappa in (1e-3, 0.3):
    jc = run(kappa, +1) - run(0.0, +1)      # correct sign
    jw = run(kappa, -1) - run(0.0, -1)      # sign of the complex non-tiled path
    jcm = run(-kappa, +1) - run(0.0, +1)
    odd, even = 0.5 * (jc - jcm), 0.5 * (jc + jcm)
    print(f"kappa = {kappa}: max|J_wrong - J_correct| / max|J_correct| = "
          f"{np.abs(jw - jc).max() / np.abs(jc).max():.2e}")
    print(f"             max|J_wrong - (odd - even)| / max|J_correct| = "
          f"{np.abs(jw - (odd - even)).max() / np.abs(jc).max():.2e}")
