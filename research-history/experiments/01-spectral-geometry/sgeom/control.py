"""GRAPE minimal-time state preparation with an always-on drift and fast local control.

Cost model (finite-copy proxy of Section 4.1): the Hamiltonian couplings are always on;
local single-qubit fields u_{i,a}(t) sigma_a^i (a = x, y) are free but bounded by u_max.
T_min(target) = smallest total time for which fidelity >= F_target is reached.
Gradients are exact (eigendecomposition / divided differences).
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import minimize

from .hamiltonians import pauli_on


def local_controls(N):
    return [pauli_on(N, i, a).toarray() for i in range(N) for a in ("X", "Y")]


class Grape:
    def __init__(self, H0, controls, psi0, target, M=40, umax=10.0):
        self.H0 = np.asarray(H0, complex)
        self.Hc = [np.asarray(h, complex) for h in controls]
        self.psi0 = psi0 / np.linalg.norm(psi0)
        self.phi = target / np.linalg.norm(target)
        self.M, self.K, self.umax = M, len(controls), umax

    def _fid_grad(self, theta, T):
        M, K = self.M, self.K
        th = theta.reshape(M, K)
        u = self.umax * np.tanh(th)
        dt = T / M
        eig = []
        psis = [self.psi0]
        for m in range(M):
            Hm = self.H0 + np.tensordot(u[m], self.Hc, axes=1)
            w, V = np.linalg.eigh(Hm)
            eig.append((w, V))
            psis.append(V @ (np.exp(-1j * w * dt) * (V.conj().T @ psis[-1])))
        o = np.vdot(self.phi, psis[-1])
        F = abs(o) ** 2
        grad = np.zeros((M, K))
        chi = self.phi.copy()
        for m in range(M - 1, -1, -1):
            w, V = eig[m]
            e = np.exp(-1j * w * dt)
            dw = w[:, None] - w[None, :]
            with np.errstate(divide="ignore", invalid="ignore"):
                Fdd = (e[:, None] - e[None, :]) / dw
            close = np.abs(dw) < 1e-10
            Fdd[close] = (-1j * dt * np.broadcast_to(e[:, None], dw.shape))[close]
            x = V.conj().T @ psis[m]
            y = V.conj().T @ chi
            Mab = np.conj(y)[:, None] * Fdd * x[None, :]
            for k in range(K):
                At = V.conj().T @ self.Hc[k] @ V
                g = np.sum(Mab * At)
                grad[m, k] = 2 * np.real(np.conj(o) * g)
            # move chi backwards: chi_{m-1} = U_m^dag chi_m
            chi = V @ (np.conj(e) * (V.conj().T @ chi))
        grad *= self.umax * (1 - np.tanh(th) ** 2)
        return F, grad.ravel()

    def optimise(self, T, restarts=4, seed=0, maxiter=400, F_target=0.99):
        rng = np.random.default_rng(seed)
        best = (0.0, None)
        for r in range(restarts):
            th0 = rng.normal(0, 0.5, self.M * self.K)
            res = minimize(self._neg, th0, args=(T,), jac=True, method="L-BFGS-B",
                           options={"maxiter": maxiter, "gtol": 1e-9})
            F = -res.fun
            if F > best[0]:
                best = (F, res.x)
            if F >= F_target:
                break
        return best

    def _neg(self, t, T):
        F, g = self._fid_grad(t, T)
        return -F, -g


def minimal_time(H0, controls, psi0, target, T_grid, F_target=0.99, M=40, umax=10.0,
                 restarts=4, bisect_steps=5, seed=0):
    """Scan T_grid upward; first success then bisection. Returns (T_min, F, history)."""
    g = Grape(H0, controls, psi0, target, M=M, umax=umax)
    hist = []
    lo = 0.0
    for T in T_grid:
        F, _ = g.optimise(T, restarts=restarts, seed=seed, F_target=F_target)
        hist.append((float(T), float(F)))
        if F >= F_target:
            hi = T
            for _ in range(bisect_steps):
                mid = 0.5 * (lo + hi)
                Fm, _ = g.optimise(mid, restarts=restarts, seed=seed + 1, F_target=F_target)
                hist.append((float(mid), float(Fm)))
                if Fm >= F_target:
                    hi = mid
                else:
                    lo = mid
            return hi, hist
        lo = T
    return np.inf, hist
