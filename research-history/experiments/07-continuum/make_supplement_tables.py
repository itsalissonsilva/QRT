"""Generate LaTeX tables for the supplement directly from saved JSON (no transcription)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parents[2] / "manuscripts/foundations" / "supplement_tables.tex"
R = lambda n: json.loads((ROOT / "results" / f"{n}.json").read_text(encoding="utf-8"))
f = lambda x, d=4: f"{x:.{d}f}"
g = lambda x: f"{x:.3g}"


def sci(x):
    m, e = f"{x:.2e}".split("e")
    return m + r"\times10^{" + str(int(e)) + "}"

lines = []
s = R("interface_selection")
lines += [r"\begin{table}[h]\centering\small",
          r"\caption{All interface-selection runs (seed 7101). Distance: interface distance to the physical interface. Held-out: total $\chi$ of $U^{(5)}$ and of $(U^{(1)})^2$ in the selected interface (physical values $4.622$ and $6.662$).}",
          r"\begin{tabular}{@{}cllccc@{}}\toprule",
          r"$m$ & start & score & distance & held-out $U^{(5)}$ & held-out $(U^{(1)})^2$\\ \midrule"]
for m in (1, 2, 3, 4):
    fam = s[f"family_m{m}"]
    nt = fam["near_truth_start"]
    lines.append(f"{m} & near & {f(nt['final_score'],3)} & {f(nt['interface_distance_to_true'],3)} & "
                 f"{f(nt['heldout']['heldout_dynamics_U5']['total_chi'],3)} & {f(nt['heldout']['heldout_time_U1sq']['total_chi'],3)}\\\\")
    for k, r in enumerate(fam["random_starts"]):
        lines.append(f" & random {k+1} & {f(r['final_score'],3)} & {f(r['interface_distance_to_true'],3)} & "
                     f"{f(r['heldout']['heldout_dynamics_U5']['total_chi'],3)} & {f(r['heldout']['heldout_time_U1sq']['total_chi'],3)}\\\\")
    lines.append(r"\midrule" if m < 4 else r"\bottomrule")
lines += [r"\end{tabular}\end{table}", ""]

lines += [r"\begin{table}[h]\centering\small",
          r"\caption{Controls: final scores of the four random starts.}",
          r"\begin{tabular}{@{}ll@{}}\toprule control & scores\\ \midrule"]
for c in ("control_m1_spectrum_matched", "control_m1_haar", "control_m3_haar_family"):
    lines.append(c.replace("control_", "").replace("_", r"\_") + " & " +
                 ", ".join(f(r["final_score"], 3) for r in s[c]["random_starts"]) + r"\\")
gz = s["gauge_commutant_of_U1"]
lines += [r"\bottomrule\end{tabular}\end{table}",
          f"Gauge check: $\\norm{{[W,U^{{(1)}}]}}={sci(gz['commutator_norm_W_U1'])}$, change of the $U^{{(1)}}$ influence matrix "
          f"${sci(gz['chi_matrix_difference_U1'])}$, held-out total influence of $U^{{(5)}}$ in the gauge-transformed interface "
          f"${f(gz['heldout_dynamics_U5']['total_chi'],3)}$ (physical: ${f(s['true_interfaces']['heldout_dynamics_U5']['total_chi'],3)}$).", ""]

d = R("dirac")
lines += [r"\begin{table}[h]\centering\small",
          r"\caption{Dirac walk: generator-independent diagnostics. The exact dispersion residual tests $\cos(aE_a)=\cos(am)\cos(ak)$; the boosted residual is $2|\cos(aE')-\cos(am)\cos(ak')|/a^2$.}",
          r"\begin{tabular}{@{}ccc@{}}\toprule $a$ & exact dispersion residual & boosted dispersion residual\\ \midrule"]
for r in d["continuum"]:
    lines.append(f"{r['a']} & {g(r['exact_dispersion_residual'])} & {g(r['boosted_dispersion_residual'])}\\\\")
lines += [r"\bottomrule\end{tabular}\end{table}", ""]

u = R("universality")
lines += [r"\begin{table}[h]\centering\small",
          r"\caption{Exact two-species Gaussian model: normal-mode velocities, and an independent check by discretisation on a harmonic chain.}",
          r"\begin{tabular}{@{}ccccccc@{}}\toprule $v_1$ & $v_2$ & $g$ & $u_-$ & $u_+$ & chain $u_\pm$ & common cone\\ \midrule"]
for r in u["model_A_exact_1p1"]["rows"]:
    lines.append(f"{r['v1']} & {r['v2']} & {r['g']} & {f(r['u_minus'])} & {f(r['u_plus'])} & "
                 f"{f(r['lattice_u'][0])}, {f(r['lattice_u'][1])} & {'yes' if r['common_cone'] else 'no'}\\\\")
lines += [r"\bottomrule\end{tabular}\end{table}", ""]
lines += [r"\begin{table}[h]\centering\small",
          r"\caption{One-loop flow (main text, Theorem 6.5) from $c/v=1.2$: nonlinear integration and the linearised power law.}",
          r"\begin{tabular}{@{}cccccc@{}}\toprule $g_0^2$ & $L$ & $v$ & $c$ & $\delta=\ln(c/v)$ & linear law\\ \midrule"]
for t in u["model_B_flow"]["trajectory"]:
    lines.append(f"{t['g0_squared']} & {t['L']} & {f(t['v'])} & {f(t['c'])} & {f(t['delta'])} & {f(t['delta_linear_powerlaw'])}\\\\")
lines += [r"\bottomrule\end{tabular}\end{table}", ""]

o = R("obstruction")
lines += [r"\begin{table}[h]\centering\small",
          r"\caption{Conditional resource bounds (main text, Theorem 5.2) with $a=\norm x=1$ and $\eta=0.1$.}",
          r"\begin{tabular}{@{}cccc@{}}\toprule $\epsilon$ & min $\norm y$ & $p$ bound & conservative $p$ bound\\ \midrule"]
for r in o["resource_bounds"]:
    lines.append(f"{r['epsilon']} & {f(r['min_norm'],1)} & {g(r['p_bound_normalised_branch'])} & {g(r['p_bound_conservative'])}\\\\")
lines += [r"\bottomrule\end{tabular}\end{table}", ""]
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(OUT)
