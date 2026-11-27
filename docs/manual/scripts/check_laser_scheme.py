#!/usr/bin/env python3
"""Toy-model check of how the laser term enters the RMG time step.

Reproduces the matrix bookkeeping of tddft_md() (rmg_tddft.cpp:1045-1352,
commit de216c0) for a density-independent 3-level Hamiltonian:
  * at the start of each step, At*M is added to H0 and Hm1 (lines 1094-1095);
  * H1 = 2 H0 - Hm1 (line 1097);
  * self-consistent loop: Omega = dt/2 (H0 + H1); P1 = exp(-i Omega) P0 exp(i Omega);
    the rebuilt Hamiltonian is the field-free one (Hmatrix never contains the field);
    loop until max|H1 - H| < 1e-8, then H1 = H;
  * advance: Hm1 = H0, H0 = H1.
The induced response Tr[P M] is compared with exact propagation under
H(t) = H_gs + a(t) M and H_gs + a(t) M / 2.
Usage:  python3 check_laser_scheme.py
"""
import numpy as np
from scipy.linalg import expm

def propagate_reference(Hgs, M, P0, a, dt, nsteps, scale):
    P = P0.copy(); out = []
    for n in range(nsteps):
        t = n * dt
        # second-order midpoint, fine substeps for an accurate reference
        sub = 20
        for s in range(sub):
            tm = t + (s + 0.5) * dt / sub
            U = expm(-1j * (dt / sub) * (Hgs + scale * a(tm) * M))
            P = U @ P @ U.conj().T
        out.append(np.trace(P @ M).real)
    return np.array(out)

def propagate_rmg(Hgs, M, P0, a, dt, nsteps):
    P = P0.copy(); H0 = Hgs.copy(); Hm1 = Hgs.copy(); out = []
    for n in range(nsteps):
        t = n * dt                      # total_time at the start of the step
        H0 = H0 + a(t) * M              # line 1094
        Hm1 = Hm1 + a(t) * M            # line 1095
        H1 = 2 * H0 - Hm1               # line 1097
        for it in range(10):            # Max_iter_scf = 10
            Om = 0.5 * dt * (H0 + H1)
            U = expm(-1j * Om)
            P1 = U @ P @ U.conj().T
            H = Hgs                     # rebuilt H never contains the field
            err = np.abs(H1 - H).max()
            H1 = H.copy()
            if err < 1e-8:
                break
        P = P1
        Hm1 = H0.copy(); H0 = H1.copy() # lines 1334, 1337
        out.append(np.trace(P @ M).real)
    return np.array(out)

if __name__ == "__main__":
    e = np.array([0.0, 0.30, 0.45])               # level energies (Ha)
    Hgs = np.diag(e).astype(complex)
    M = np.array([[0, 0.8j, 0.3], [-0.8j, 0, 0.5j], [0.3, -0.5j, 0]])  # Hermitian
    P0 = np.diag([1.0, 0.0, 0.0]).astype(complex)
    w, t0, tau, E0 = 0.30, 150.0, 40.0, 1e-4
    a = lambda t: E0 * np.sin(w * t) / w * np.exp(-((t - t0) / tau) ** 2)
    dt, nsteps = 0.2, 2000
    r_rmg = propagate_rmg(Hgs, M, P0, a, dt, nsteps)
    r_full = propagate_reference(Hgs, M, P0, a, dt, nsteps, 1.0)
    r_half = propagate_reference(Hgs, M, P0, a, dt, nsteps, 0.5)
    base = np.trace(P0 @ M).real
    d_rmg, d_full, d_half = r_rmg - base, r_full - base, r_half - base
    print("max |response|:  RMG scheme %.4e   full field %.4e   half field %.4e"
          % (np.abs(d_rmg).max(), np.abs(d_full).max(), np.abs(d_half).max()))
    print("ratio RMG / full field = %.4f" % (np.abs(d_rmg).max() / np.abs(d_full).max()))
    print("max |RMG - half field| / max|half field| = %.2e"
          % (np.abs(d_rmg - d_half).max() / np.abs(d_half).max()))
