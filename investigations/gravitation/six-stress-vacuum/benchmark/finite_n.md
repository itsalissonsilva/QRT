# Finite-rank test of the vacuum normalization in ABJM

In full \(U(N)_k\times U(N)_{-k}\) ABJM the vacuum sphere free energy \(F=-\log|Z_{S^3}|\) and the stress-tensor two-point normalization \(c_T\) give

\[
r=\frac{\eta_F}{\eta_{c_T}}=\frac{64F}{\pi^2 c_T}
  =1-\frac{3}{2kN}
       +O\!\left(\frac{\log N}{N^{3/2}}\right)
\]

at fixed positive level \(k\). Here a free real scalar has \(c_T=1\). The two calibrations use \(\eta_F=F/(2\pi L^2)\) and \(\eta_{c_T}=\pi c_T/(128 L^2)\). These are the conversions to area density in leading four-dimensional Einstein holography. Their dimensionless ratio uses only two boundary vacuum observables. This test needs neither a prepared matter source nor a bulk area measurement.

## Derivation from the mass-deformed sphere

Take the mass coordinate \(m=m_+\) and hold \(m_-=0\), in units of the sphere radius. In these conventions \(c_T=(64/\pi^2) F''(0)\) by the supersymmetric stress-multiplet Ward relation. For the round sphere the perturbative partition function reads

\[
Z=C^{-1/3}e^{A_m}\operatorname{Ai}\!\left[C^{-1/3}(N-B)\right],\qquad
C=\frac{2}{k\pi^2(1+m^2)},\quad B=\frac{k}{24}+\frac{2-m^2}{6k(1+m^2)}.
\]

The additive term \(A_m=[A(k)+\mathrm{Re}\,A(k(1+im))]/2\) is independent of \(N\). The nonperturbative terms in the full partition function are exponentially suppressed relative to the Airy result at large \(N\) and fixed \(k\). Sources give the round-sphere localization and its mass and stress conventions. [Nosaka](https://arxiv.org/abs/1512.02862), [Chester, Kalloor and Sharon](https://arxiv.org/abs/2102.05643), [Bobev, Hong and Reys, Eqs. (2.2)–(2.7) and (2.22)–(2.24)](https://arxiv.org/abs/2210.09318).

The large-positive-argument Airy expansion gives

\[
F(m)=\frac{\pi\sqrt{2k}}3 N^{3/2}\sqrt{1+m^2}
   \left[1-\frac{3B(m)}{2N}\right]+O(\log N).
\]

At zero mass \(B(0)=(k^2+8)/(24k)\) and \(B''(0)=-1/k\). The leading factor \(\sqrt{1+m^2}\) and its second derivative both equal one there. In the quotient \(F(0)/F''(0)\) the contribution from \(B(0)\) cancels, leaving \(3 B''(0)/(2N)=-3/(2kN)\). Equivalently the \(1/N\) coefficients of \(F\) and \(c_T\), relative to their own leading terms, are \(-(k^2+8)/(16k)\) and \((16-k^2)/(16k)\). The \(\log N\) in the free energy first enters the ratio at relative order \(N^{-3/2}\). Removing a decoupled \(O(1)\) free sector at \(k=1\) also leaves the displayed \(1/N\) term unchanged. All numbers below retain the full \(U(N)\) theory.

## Exact small ranks

| \(k\) | \(N\) | \(F\) | \(c_T\) | \(64F/(\pi^2 c_T)\) |
|---:|---:|---:|---:|---:|
| 1 | 1 | \(\log 4\) | 16 | 0.5618439422 |
| 1 | 2 | \(\log(16\pi)\) | \(112/3\) | 0.6804126138 |

The first theory is the free abelian model. The second contains an interacting sector. These entries use exact finite-rank partition functions and charges, independently of the large-rank expansion. They establish that the equality \(64F=\pi^2 c_T\) fails at finite rank even in nonabelian ABJM. [Hatsuda, Moriyama and Okuyama](https://arxiv.org/abs/1207.4283), [Chester, Lee, Pufu and Yacoby, Sec. 5](https://arxiv.org/abs/1406.4814).

## Numerical large-rank checks

| \(N\) | \(r\), \(k=1\) | \(N(1-r)\), \(k=1\) | \(r\), \(k=2\) | \(N(1-r)\), \(k=2\) |
|---:|---:|---:|---:|---:|
| 16 | 0.9286279489 | 1.14195282 | 0.9679614700 | 0.51261648 |
| 64 | 0.9795671449 | 1.30770273 | 0.9904151654 | 0.61342942 |
| 256 | 0.9945529720 | 1.39443917 | 0.9973734435 | 0.67239847 |
| 1024 | 0.9985924124 | 1.44136975 | 0.9993102215 | 0.70633316 |
| 4096 | 0.9996417443 | 1.46741527 | 0.9998228359 | 0.72566417 |
| \(N\to\infty\) | 1 | \(3/2\) | 1 | \(3/4\) |

The large-rank table evaluates the all-orders perturbative Airy sector. No numerical bound on omitted instantons at a particular rank is used. An analytic mass derivative and a Richardson-extrapolated mass derivative of the complete perturbative Airy expression agreed to \(5.7\times10^{-10}\) relative accuracy over the 14 evaluations. The independent variable in this derivative is the physical background *flavor mass* on the sphere. The source rotations in the Lorentzian experiment are unrelated. Reproduce with \(\texttt{python investigations/gravitation/six-stress-vacuum/benchmark/finite_n.py}\). [Implementation](finite_n.py), [evaluated free energies, charges and ratios](finite_n.json).

## Consequence for the shear experiment

Agreement of the vacuum calibrations holds at leading order in \(N\). The \(1/N\) splitting measures a genuine difference between two boundary observables. Interpreting a finite-rank disk constant as an ordinary local area coefficient or converting finite-rank \(c_T\) into an exact four-dimensional Newton constant would require an additional bulk derivation. Higher-curvature and quantum corrections can distinguish sphere entropy and stress response. Determining their effect on a prepared shear would require a corrected entropy functional, dynamics and probe dictionary. The six-component source test uses the leading bulk limit. [Bobev, Charles, Hristov and Reys](https://arxiv.org/abs/2106.04581).
