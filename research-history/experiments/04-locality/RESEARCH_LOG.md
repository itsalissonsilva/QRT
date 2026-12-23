# WP4 continuation research log

Date: 2026-11-27 (America/Sao_Paulo). This continuation preserves the inherited reports, scripts and JSON files. New work is identified explicitly below and in the five WP4 reports.

## Recovery

- Read the proposal, WP1, WP2, WP3A–D and WP4 interim report. No AGENTS.md found in the workspace.
- Original A probes and D clock study completed. B modular simulations and coarse-order study have outputs. C and E implementations/reports are absent.
- `B/results/coarse_order.json` exists: rewriting MM medians 1.876, 1.753, 2.293 under retention 1, .5, .25; both late-generation restrictions return null, not a measured dimension. Minkowski controls remain near 2 and 3.
- `B/modular_inclusion.py` does not generate `modular_lie_algebra*.json`; the latter's generating script is missing. Recover this provenance gap rather than claiming exact reproduction.
- Clock audit: `reading()` multiplies its already normalized peak by N=24; stored "visibility" values need division by 24. Uniform ladder and shifted-spin spectra differ only by an additive constant and are not three independent clock mechanisms. Truncated oscillator states do not have exactly the requested mean energy. General matter superpositions do not produce a single universal reading peak.
- The interim V2 derivation is mentioned but no separate derivation file has been found. The continuation will provide a complete local hinge proof.

## Work plan and status

1. Replica bridge — complete as a geometric derivation; microscopic equality remains open.
2. Modular reconstruction and positivity — analysis and benchmarks complete; Kähler–Wiesbrock primary-text verification remains inaccessible and HKM access is partial.
3. Four-dimensional curvature valuation — proof, boundary/non-manifold controls, scaling and Schläfli checks complete.
4. Coarse order — paired thinning, controls and bounded-in-degree counterexample complete; no continuum reconstruction claimed.
5. Clocks, spectral hierarchy, heat kernel and microscopic bridge — investigations complete, with the unproved physical arrows explicitly recorded.
6. Five reports, corrigenda, reproduction/source ledgers and 24 regression cases — delivered and checked.

All claims will distinguish literature, original derivations, numerical observations and unproved physical interpretation. No derivation of Einstein dynamics is presumed.

## Checkpoint 1 — geometry and replicas

- Recovered a partial original WP4 brief from the earlier chat; saved with an explicit retrieval-truncation notice.
- Added `geometry.py`, `C/curvature_valuation.py`, `E/replica_bridge.py`. Existing files untouched.
- Proved the hinge coefficient is `2*pi-pi*chi(link)-sum(theta)`. Circle/interval links give interior/boundary Regge coefficients. Two 4-simplices sharing only a triangle violate the ordinary boundary formula by pi times that triangle's area.
- Unit 4-cube V2=6; manifold identity errors <=9.3e-14. Curved closed S4 and a perturbed 4-ball pass. Central-difference Schlaefli error decreases quadratically to 1.45e-8; total-action variation error 4.43e-9.
- Integer cone covers, n=1..4: action excess `I(n)-n I(1)=(n-1)*hinge_measure/(4G)` to 3.7e-15. Analytic continuation is the specified fixed-sector cone family, not inferred uniquely from integer samples. Replica derivative errors <8e-12.
- Additional audit finding: inherited signalling test fixes all other inputs to maximally mixed. It detects a restricted marginal influence, not the full operational signalling relation. A CNOT counterexample will be included.

## Checkpoint 2 — targeted calculations and theorem audit

- Paired thinning keeps rewriting MM medians at 1.96, 1.97, 1.93. Original intervals span only 40–55 elements; chain fits are unreliable. Late windows have insufficient depth.
- Binary merge encoding preserves an 80-event 3D sprinkling's marked order at maximum microscopic in-degree two (783 total vertices).
- Massive 1+1 modular-generator benchmark converges on smooth packets; it assumes a continuum representation and is not a finite exact HSMI.
- Added passivity, thermal GNS, CNOT, relative-entropy/BKM and clock-channel counterexamples/audits.
- Wills-product and rectangle heat checks support a graded composition proposal, not a quantum spectral theorem.
- Regression suite: 24 passed (`python -m pytest research-history/experiments/04-locality/tests -q`).
- Primary statements read in Araki–Zsidó, Guido–Longo–Wiesbrock, BDFS, Pusz–Woronowicz, Malament, Page–Wootters, Höhn–Smith–Lock, Kissinger–Uijlen, CMS, spectral-action and replica sources. Kähler–Wiesbrock full text remains inaccessible; HKM theorem 6 is visible in an indexed original scan, but complete access remains limited.
- WP4C and WP4E drafted. WP4A/B/D and source/reproduction ledgers remain; final numerical and cross-reference audit pending.

## Final checkpoint — delivered package

- All five requested reports are in `research-history/experiments/reports/`, about 12,800 words in total. WP4E contains the ten-part executive synthesis, explicit Q1–Q7 answers, the exact replica proof and focused WP5 acceptance criteria. WP4A contains all ten required corrections plus additional audit findings.
- WP4B distinguishes standard pairs from standard inclusions, gives explicit modular-intersection compatibility, a massive 1+1 numerical benchmark and a full 3+1 massive generator control. Known momentum geometry is clearly labeled as an input to those controls.
- Added `README.md`, `LITERATURE_VERIFICATION.md`, `VALIDATION.txt`, and final-state `ARTIFACT_MANIFEST.json`.
- Validation: 24 regression tests passed in 4.20 seconds. New result JSON files and all inherited research-history/experiments/04-locality JSON parse; report math delimiters are balanced and local package links resolve. Reported numerical tables were compared with saved outputs. Inline mathematics was normalized for Markdown.
- No original experiment/report was deliberately modified or rerun unnecessarily. Final hashes provide future comparison, not a retrospective pre-work baseline.
- Outstanding scientific questions are results of the investigation: selection of modular incidence, a quantum V2 resource theory, physical calibration/universality, a common microscopic replica/effective-action dictionary and a derived Newton constant. None is represented as solved.
- Outstanding access items: full Kähler–Wiesbrock primary theorem and full HKM primary audit. HKM's original theorem excerpt and Malament's complete relevant statements were accessible. The two limitations appear in the synthesis and source ledger; obtaining the missing texts is the specific resumption task if the user supplies access.
