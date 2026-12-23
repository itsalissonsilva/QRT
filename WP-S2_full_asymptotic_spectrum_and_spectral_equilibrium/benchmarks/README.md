# Mathematical benchmark datasets

The 13 `.npz` tensors are constructed deterministically by `code/run_experiments.py`; the random seed is 20261128. Dimensions and cut spectra are in `results/multipartite.json`. Each stored benchmark state is unit norm. The direct-sum counterexample stores unit-norm U,V and their **unnormalized** block direct sum, whose norm is √2.

Families: GHZ3; filtered GHZ3 with probabilities (2/3,1/3); W3; disjoint Bell pairs; cluster4; five-cycle graph state; shared-label hypergraph; CCZ phase hypergraph state; AME(4,3)/perfect tensor; random4; CNOT, Toffoli and Haar3 unitary Choi vectors.

The two notions of hypergraph tensor are kept separate. The random/CCZ quantum values are bounded, not certified by a local entropy optimizer. The Choi states keep each reference/output qubit as its own party. The isometry comparison is generated from the matched GHZ/W states and is described with its exact support convention in report B.
