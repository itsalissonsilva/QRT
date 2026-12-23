# WP7 validation record

28 November 2026.

## Regression tests

`python -m pytest research-history/experiments/07-continuum/tests -q` gives **17 passed** (about 3 s).

The tests cover:

- **Influence:** the χ formula against direct commutators; faithfulness on product unitaries; the CNOT mixed-background error; the SWAP no-signalling pattern.
- **Windows:** lattice relations; history consistency (including a fresh recomputation); product-state defects matching the WP6 values to 2e-6; the scaling-limit rate; the operator system that is not an algebra; dilation independence.
- **Expectations:** the classification forcing a product state.
- **Obstruction:** exact family values; random cross-term bound; resource table; F_q identities.
- **Dirac:** band bound; reproduction of the WP6 table to 2e-6; exact dispersion; causal support; port degree; unequal-speed limit; a fresh Trotter bound.
- **Universality:** Gaussian normal modes; one-loop coefficients against closed forms and the Lorentz-invariant values; derivative 1/(24π²); monotone but slow decrease of the flow.
- **Interface selection:** analytic gradient against finite differences; invisibility of the commutant gauge; ordering of selection outcomes and held-out predictions.

## Independent reproduction of WP6 numbers

| Quantity | WP6 | WP7 (independent code) |
|---|---|---|
| Product-state defects | 0.351308, 0.452789, 0.505799 | 0.3513075, 0.4527885, 0.5057990 |
| Collision-limit errors | 0.00204264 … 0.000253697 | identical |
| Dirac evolution error (a = 0.2 … 0.025) | 0.119145 … 0.0146961 | identical |
| Held-out boost error | 0.226307 … 0.0261323 | identical (matrix log instead of arctan) |
| Unequal-velocity limit | 3.456 | 3.455924 |
| Obstruction family | ε = 3λ/2, √(1−λ²) | exact |

## Manuscript build

- `tectonic -X compile main.tex` produces 33 pages with no undefined references or citations and no overfull boxes.
- The supplement compiles to 3 pages; its tables are generated from JSON.
- Pages were rendered and inspected visually: title and abstract page, the Table 3 page, the Table 7 page and the supplement page.
- Figure 1 was inspected: no label collisions after two layout fixes.

## Physical acceptance

| Area | Status |
|---|---|
| Interface selection | Partial closure: axiom plus insufficiency theorem plus conditional family result |
| Universality | Negative in 1+1 Gaussian models; conditional and logarithmic in 3+1 |
| Modular reconstruction | Conditional test only |
| Gravity | Benchmark only |

No result was promoted beyond its evidence.
