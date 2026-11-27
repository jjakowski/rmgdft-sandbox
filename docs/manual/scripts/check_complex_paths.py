#!/usr/bin/env python3
"""Self-consistent toy model of the four complex propagation paths.

The code stores operator matrices as O_ab = <u_a|O|u_b> and builds the density
from rho = sum_ab u_a P_ab u_b^*.  Two routines deviate in the complex case:
  * commutp (commutp2.cpp:449-457, all complex paths except GPU+tiled)
    propagates with exp(+i Omega) P exp(-i Omega);
  * HmatrixUpdate, CPU block-cyclic branch (HmatrixUpdate.cpp:350-395),
    stores the transpose <u_b|dV|u_a> of the potential matrix.
This script propagates a pair of k points (k, -k), u_{-k} = conj(u_k), with a
local Hartree-like kernel and a velocity-gauge kick in the first step, and
compares the k-summed current Tr[P M] of each path with the correct scheme.
Usage:  python3 check_complex_paths.py
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(7)
ng, n = 40, 6                      # grid points, active states
# orbitals at k: orthonormal complex vectors on the grid
uk = np.linalg.qr(rng.normal(size=(ng, n)) + 1j * rng.normal(size=(ng, n)))[0]
us = [uk, uk.conj()]               # k and -k
eps = np.sort(rng.uniform(0, 1.2, n))
occ = np.array([1, 1, 0, 0, 0, 0], float)
Mk = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Mk = 0.5 * (Mk + Mk.conj().T)
Ms = [Mk, -Mk.conj()]              # M_{-k} = -conj(M_k)
K = rng.normal(size=(ng, ng)); K = 0.3 * (K + K.T) / ng    # local kernel, real symmetric

def density(Ps):
    return sum(0.5 * np.einsum('ga,ab,gb->g', u, P, u.conj()).real for u, P in zip(us, Ps))

rho0 = density([np.diag(occ).astype(complex)] * 2)

def run(kappa, sign=+1, transpose_dV=False, dt=0.1, nsteps=600, nscf=30):
    Ps = [np.diag(occ).astype(complex) for _ in us]
    H0 = [np.diag(eps).astype(complex) for _ in us]
    J = []
    for s in range(nsteps):
        H1 = [h.copy() for h in H0]
        for it in range(nscf):
            P1 = []
            for i in range(2):
                ext = 0.5 * kappa * Ms[i] if s == 0 else 0.0   # start-point only, as in the code
                Om = 0.5 * dt * (H0[i] + ext + H1[i])
                U = expm(-1j * sign * Om)
                P1.append(U @ Ps[i] @ U.conj().T)
            dV = K @ (density(P1) - rho0)
            newH = []
            for i, u in enumerate(us):
                V = u.conj().T @ (dV[:, None] * u)
                newH.append(np.diag(eps) + (V.T if transpose_dV else V))
            err = max(np.abs(a - b).max() for a, b in zip(newH, H1))
            H1 = newH
            if err < 1e-12:
                break
        Ps, H0 = P1, H1
        J.append(sum(0.5 * np.trace(P @ M).real for P, M in zip(Ps, Ms)))
    return np.array(J)

if __name__ == "__main__":
    for kappa in (1e-4, 0.2):
        ref = run(kappa) - run(0.0)
        refm = run(-kappa) - run(0.0)
        odd, even = 0.5 * (ref - refm), 0.5 * (ref + refm)
        s = np.abs(ref).max()
        for label, sign, tr in [("GPU tiled     (correct)", +1, False),
                                ("GPU non-tiled / CPU tiled", -1, False),
                                ("CPU block-cyclic        ", -1, True)]:
            j = run(kappa, sign, tr) - run(0.0, sign, tr)
            print(f"kappa={kappa:6g}  {label}:  |J-J_ref|/|J_ref| = {np.abs(j-ref).max()/s:.2e}"
                  f"   |J-(J_odd-J_even)|/|J_ref| = {np.abs(j-(odd-even)).max()/s:.2e}")
