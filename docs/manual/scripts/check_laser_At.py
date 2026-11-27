#!/usr/bin/env python3
"""Check the closed-form vector potential of the RMG laser pulse.

RMG (rmg_tddft.cpp:1075-1096, commit de216c0) adds At * sum_a kappa_a M_a to
the Hamiltonian, where the input documents the field as
    E(t) = E0 cos(w t) exp[-(t - t0)^2 / tau^2].
In atomic units with q_e = -1 the velocity-gauge coupling is (1/c) A.p, and
A(t) = -c * int_{-inf}^t E(t') dt'.  Hence the coefficient of E0 * M should be
    a_ref(t) = -F(t),   F(t) = int_{-inf}^t cos(w t') exp[-(t'-t0)^2/tau^2] dt'.
This script compares the code's At with F(t) obtained by direct quadrature and
with the corrected closed form that uses exp(i w t0).
Usage:  python3 check_laser_At.py
"""
import numpy as np
from scipy.special import erf          # accepts complex arguments
from scipy.integrate import cumulative_trapezoid

HA_EV = 27.211386245988

def at_code(t, w, t0, tau):
    """Literal transcription of rmg_tddft.cpp:1078-1092."""
    g = (t - t0) / tau
    wt = w * t
    ab = w * tau
    if ab < 10.0:
        tt0 = (erf(g - 0.5j * ab) + 1.0) * np.exp(1j * wt)
        return np.sqrt(np.pi) * tau / 2.0 * np.exp(-ab * ab / 4.0) * tt0.real
    return 1.0 / w * np.sin(wt) * np.exp(-g * g)

def F_closed(t, w, t0, tau):
    """Corrected closed form of F(t): phase exp(i w t0)."""
    ab = w * tau
    z = (erf((t - t0) / tau - 0.5j * ab) + 1.0) * np.exp(1j * w * t0)
    return np.sqrt(np.pi) * tau / 2.0 * np.exp(-ab * ab / 4.0) * z.real

def F_quad(t, w, t0, tau, n=400001):
    """F(t) by trapezoidal quadrature from t0 - 12 tau."""
    tt = np.linspace(min(t.min(), t0 - 12 * tau), t.max(), n)
    f = np.cos(w * tt) * np.exp(-((tt - t0) / tau) ** 2)
    return np.interp(t, tt, cumulative_trapezoid(f, tt, initial=0.0))

def report(label, w_ev, t0, tau):
    w = w_ev / HA_EV
    t = np.linspace(0.0, t0 + 4 * tau, 4001)
    fq = F_quad(t, w, t0, tau)
    fc = F_closed(t, w, t0, tau)
    code = np.array([at_code(x, w, t0, tau) for x in t])
    scale = np.abs(fq).max()
    print(f"{label}: omega = {w_ev} eV ({w:.5f} Ha), t0 = {t0}, tau = {tau}, "
          f"omega*tau = {w*tau:.3f}")
    print(f"   max|F_closed - F_quad| / max|F| = {np.abs(fc - fq).max()/scale:.2e}")
    print(f"   max|At_code - F_quad| / max|F|  = {np.abs(code - fq).max()/scale:.2e}")
    print(f"   max|At_code + F_quad| / max|F|  = {np.abs(code + fq).max()/scale:.2e}"
          "   (comparison with the physically required -F)")
    print(f"   At_code(t_end) = {code[-1]: .3e},  F(t_end) = {fq[-1]: .3e},  "
          f"exact F(inf) = {np.sqrt(np.pi)*tau*np.exp(-(w*tau)**2/4)*np.cos(w*t0): .3e}")
    return t, fq, code

if __name__ == "__main__":
    report("A  short pulse ", 1.5, 200.0, 50.0)
    report("B  t0 = 0      ", 1.5,   0.0, 50.0)
    report("C  just below 10", 3.0, 300.0, 90.0)
    report("D  just above 10", 3.0, 300.0, 92.0)
