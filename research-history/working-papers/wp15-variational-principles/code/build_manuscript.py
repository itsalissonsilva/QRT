"""Assemble the complete theoretical draft from the reviewed chapter sources.

This is deterministic text authoring, not a scientific calculation.
All mathematical proofs and qualifications are retained in the integrated file.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = [
    ("WP15A_model_independent_qrt_foundations.md", "1. Quantum relational foundations and representations"),
    ("WP15B_universal_spectral_modular_geometry.md", "2. Genuine spectral geometry and universal modular scaling"),
    ("WP15C_fundamental_quantum_equilibrium.md", "3. Physical equilibrium and the information missing from conditional states"),
    ("WP15D_relational_geometry_statistical_mechanics.md", "4. Statistical mechanics of dynamical quantum shapes"),
    ("WP15F_physical_constraints_and_modular_charges.md", "5. Local transfer, physical constraints and modular charges"),
    ("WP15E_relational_partition_functions_and_effective_actions.md", "6. Common partition functions and the replica variational bridge"),
    ("WP15G_spectral_modular_gravitational_equilibrium.md", "7. Conditional spectral–modular gravitational equilibrium"),
    ("WP15H_substrate_independent_realizations.md", "8. Substrate-independent realizations and alternatives"),
    ("WP15I_unified_quantum_relational_theory.md", "9. Unified theory, conjectures and scientific status"),
]

FRONT = r"""# Quantum Relational Theory: Spectral Geometry, Modular Relativity and Conditional Gravitational Equilibrium

**Comprehensive theoretical manuscript draft — 28 November 2026**

## Abstract

We formulate Quantum Relational Theory as a proposed substrate-independent architecture in which quantum processes, states, accessible observable algebras, resource transformations and statistical measures have distinct roles. Genuine asymptotic resource spectra can constrain intrinsic geometry; actual state–algebra modular structures can support relativistic localization; a physical coupled entropy principle can then imply a gravitational response. These three steps require separate hypotheses.

We prove a general compact-time strong convergence theorem for bounded modular phases of strongly convergent positive contractions when the limiting contraction has no endpoint atoms, allowing cutoff endpoint spectra without a uniform spectral gap. Physical CAR, regular CCR and conditional relative-modular applications are distinguished from that analytic result. We identify two limitations of conditional information principles: a moving self-reference leaves a zero-relative-entropy valley, and normalized conditional states can omit scalar counting weights that determine geometry forces.

A finite quantum shape–matter system provides an independent positive statistical result. Actual shape operators, a nonconstant ambient volume, physical exchange dynamics and an ordinary charge-sector Hilbert trace yield a nontrivial entropy maximum. Equal independently counted excitation branches make the geometry–matter marginal modular sum scalar on the physical shell. Consequently nonzero first-order geometry and matter entropy variations compensate at fixed volume and charges; unequal counts fail the same test. A physical charge-sector extension proves a restricted local-transfer statement.

Finally, a common trace replica construction yields an exact mixed-derivative criterion relating action and entropy stationarity. A stable two-level action saddle with nonzero entropy gradient disproves the unrestricted implication. Combining independently realized spectral curvature, correctly normalized modular stress response and an explicit generalized-entropy equilibrium premise gives a conditional linearized Einstein theorem. No current common model supplies all its physical premises. Minimal QRT retains that equilibrium premise as a postulate; strong QRT seeks its derivation from an independent relational dynamics and measure.

## Introduction: the physical question

The motivating proposal is that geometry should describe quantum relationships rather than be inserted as an unexplained background. This does not mean that every relationship is entanglement or that a graph of pairwise entropies determines spacetime. A resource conversion, an intervention-induced signal, a regional algebra inclusion, a statistical constraint and a state correlation have different operational meanings. A theory that equates them by terminology can appear unified while leaving its central physical identifications unproved.

The programme investigated here has three mathematical pillars. The first is the asymptotic spectrum of a genuine resource semiring: it constrains which conversion prices can coexist under composition, and in suitable compatible realizations it supports intrinsic geometry. The second is modular theory: a standard state–algebra pair has canonical modular data, and additional inclusion, spectrum and localization hypotheses can reconstruct relativistic structure. The third is gravitational entanglement equilibrium: a coupled entropy variation, when combined with an independently realized area–curvature identity and a matter modular first law, implies a gravitational equation.

The difficulty lies in the arrows between these pillars. A resource spectrum need not retain normalized state amplitudes, symplectic data or mechanical forces. An arbitrary modular flow need not be geometric. A global entropy maximum need not make each region stationary. A common action and replica entropy need not share stationary configurations. The present work makes these distinctions precise and asks what independent physical information can close them.

Two versions of the programme must therefore be kept separate. **Minimal QRT** is a coherent conditional framework with an explicit gravitational equilibrium postulate. **Strong QRT** asserts that an independently specified relational dynamics, constraint system and measure generate the required phase and derive that postulate on a nontrivial physical domain. The first admits rigorous conditional theorems. The second requires a common physical realization; joining successful calculations from unrelated models does not establish it.

The main new physical test uses quantum tetrahedral shape variables with matter exchange, rather than another larger fixed-geometry fermion calculation. Its state counting and constraints are fixed before its entropies are evaluated. The resulting cancellation is a real statistical mechanism with a full tangent-space certificate, but its geometric subsystem entropy has not been identified with spectral area. A separate exact trace calculation exposes the additional condition needed by the effective-action route. Together these results advance the variational question without claiming a completed gravitational derivation.

## Claims, evidence and organization

This draft integrates the complete reviewed chapter texts, including their proofs, primary citations, counterexamples and reproducible evidence. The lettered equation and theorem identifiers are retained so that the mathematical statements can be checked against their individual reports and datasets. Chapters 4–5 are placed before the replica analysis to make the physical model and its variation domain explicit first.

The main results are:

1. A conditional common-description theorem for operational quantum states/algebras and a genuine tensor-resource sector, together with a control-algebra reconstruction of subsystem structure.
2. An abstract modular-phase scaling theorem, physical applications with explicit regularity, and counterexamples separating phase convergence from generator, conjugation and intersection convergence.
3. Exact information-projection and normalization diagnostics that distinguish conditional matter equilibrium from a force on physical geometry.
4. An independently counted dynamical quantum-shape ensemble with nonzero compensating entropy responses and a count-derived local charge certificate.
5. An exact constrained replica mixed-derivative theorem and a stable common-trace action/entropy counterexample.
6. A substrate-independent conditional spectral–modular gravitational implication with explicit reference subtraction, physical comparison and small-region error requirements.

“Proved here” means that a proof appears in this investigation. It does not certify historical novelty. Known mathematical ingredients and imported primary theorems are identified in the chapters and [source audit](ledgers/literature_verification.md). The historical development of the local research programme is recorded [separately](ledgers/historical_development.md).

The strongest unqualified foundational gravitational level is **F3, conditional gravitational theory**, with substantial but limited F4 statistical progress. The new **R3 realization concerns quantum intrinsic shapes**, whereas the earlier qualified R2 modular-localization realization is a different system. F5 and R4, derived gravitational equilibrium and its common physical realization, remain open.

The [diagnostic figure](figures/WP15_variational_diagnostics.png) displays finite-model results only. It does not compare the spin entropy with a spectral-area curve or present a numerical gravity solution.

---

"""

END = r"""

---

## Reproducibility and audit appendices

The [reproduction guide](README.md) runs the independent finite calculations and validates the package. The [validation record](data/package_validation.json) distinguishes analytic proofs, finite numerical checks, source-level assertions and artifact integrity. The audit also checks that the preserved WP12–WP14 artifacts and the original WP15 request have unchanged hashes relative to the recorded baseline.

The mathematical and physical assumptions are indexed in the [foundational axiom ledger](ledgers/foundational_axioms.md), the [theorem-dependency graph](ledgers/theorem_dependencies.md), the [postulate/conjecture ledger](ledgers/physical_postulates_and_conjectures.md), the [variational comparison](ledgers/variational_principle_comparison.md), and the [negative-result ledger](ledgers/negative_results.md). Primary-source reading depth and unresolved access limitations are recorded in the linked topical source ledgers.

The finite state-counting equilibrium is not a relativistic vacuum. The shape subsystem entropy is not a derived spectral-area entropy. The action-saddle counterexample is a mechanical trace model, not an emergent metric. The conditional gravitational theorem uses a common physical geometry, stress tensor, entropy density and nontrivial comparison domain that no current realization in this programme supplies simultaneously. These are scientific boundaries of the result, not omitted steps in a claimed proof.

This is a research manuscript draft. No journal submission or external correspondence is part of its preparation.
"""

def main():
    pieces = [FRONT]
    for filename, title in CHAPTERS:
        content = (ROOT / filename).read_text(encoding="utf-8-sig")
        lines = content.splitlines()
        assert lines and lines[0].startswith("# "), filename
        body = []
        for line in lines[1:]:
            # Keep the top-level draft hierarchy coherent while retaining IDs.
            if line.startswith("#"):
                line = "#" + line
            body.append(line)
        pieces.append(f"\n## {title}\n" + "\n".join(body) + "\n\n---\n")
    pieces.append(END)
    path = ROOT / "Quantum_Relational_Theory_Foundations_and_Gravitational_Equilibrium.md"
    path.write_text("".join(pieces), encoding="utf-8")
    print(f"Integrated manuscript written: {len(path.read_text(encoding='utf-8').split()):,} whitespace-delimited words.")

if __name__ == "__main__":
    main()
