# What constitutes a quantum relation?

*Quantum Relational Theory · Review note 01*

## 1.1. The fundamental hypothesis

In general relativity we describe spacetime by a differentiable manifold $M$ equipped with a Lorentzian metric $g_{\mu\nu}$. The metric determines which events can be causally connected, how much proper time elapses along a timelike curve and how we measure spatial distances on a spacelike hypersurface.

The fundamental hypothesis of Quantum Relational Theory (QRT) is that spacetime is a geometric representation of physical quantum relations and that gravitation describes the equilibrium response of these relations.

To see what this hypothesis requires, suppose we want to determine the distance between two quantum systems $A$ and $B$ without assigning them positions in a space of prescribed geometry. Before we can ask how far apart they are, we need to explain what distinguishes $A$ from $B$.

## 1.2. What is a subsystem?

Consider a quantum system described by a Hilbert space $\mathcal H$, a density operator $\rho$ and a Hamiltonian $H$. If $\dim\mathcal H=4$, we can choose an identification

$$
\mathcal H\simeq\mathbb C^2\otimes\mathbb C^2
$$

and interpret the system as two qubits. In this representation the observable algebras of $A$ and $B$ are

$$
\mathcal A_A=M_2(\mathbb C)\otimes I,
\qquad
\mathcal A_B=I\otimes M_2(\mathbb C).
$$

Every element of $\mathcal A_A$ commutes with every element of $\mathcal A_B$, and together the two algebras generate the full matrix algebra on $\mathcal H$. These properties, however, do not determine the decomposition uniquely. For any unitary $U$ on $\mathcal H$, the algebras

$$
\widetilde{\mathcal A}_A=U\mathcal A_AU^\dagger,
\qquad
\widetilde{\mathcal A}_B=U\mathcal A_BU^\dagger
$$

satisfy the same conditions. We might expect that specifying the state and the dynamics would remove this ambiguity. A simple example shows why it can persist.

### Two decompositions with the same state and Hamiltonian

Let

$$
\rho=|00\rangle\langle00|,
\qquad
H=\Delta |1\rangle\langle1|\otimes I,
\qquad \Delta>0.
$$

Take $U$ to be the controlled-NOT gate with the first qubit as control. It leaves $|00\rangle$ unchanged and preserves the subspace in which the first qubit is excited, so

$$
U\rho U^\dagger=\rho,
\qquad
UHU^\dagger=H.
$$

Now consider the Pauli operator $X$ acting on the first qubit. Under the same transformation,

$$
U(X\otimes I)U^\dagger=X\otimes X.
$$

In the original decomposition, $X\otimes X$ flips both qubits. In the transformed decomposition it belongs to $\widetilde{\mathcal A}_A$ and acts on $A$ alone. To decide which algebra describes laboratory $A$, we need to know which of these operations the experimenter can perform using the controls available there.

The triple $(\mathcal H,\rho,H)$ is therefore insufficient in general to identify the physically accessible subsystems.

## 1.3. Physical accessibility

Imagine three laboratories $A$, $B$ and $C$. We can describe the preparations and measurements available to each laboratory, which transformations require cooperation between laboratories and which operations can be performed in sequence or in parallel. None of these specifications requires us to assign coordinates to the laboratories.

This motivates the first postulate of QRT.

**Postulate 1. Physical accessibility and composition**

The underlying quantum theory specifies the regions of physical access, their observable algebras, the admissible processes and their composition, the states, charges, physical measure and comparison maps independently of any spacetime geometry.

We have already assumed a physical organization of the degrees of freedom. What remains to be established is whether this organization admits a geometric description and, if so, which properties of that geometry the physical data determine.

## 1.4. The quantum relational system

We can collect the data of a quantum relational system in the following notation.

$$
\mathfrak Q=
\left(
\mathscr R,
\{\mathcal A_R\},
\{\iota_{RS}\},
\mathcal P,
\mathcal S,
\mathcal C
\right).
$$

| Symbol | Physical meaning |
| --- | --- |
| $\mathscr R$ | Regions of physical access, ordered by inclusion |
| $\mathcal A_R$ | Algebra of observables accessible in $R$ |
| $\iota_{RS}$ | Embedding of $\mathcal A_R$ into $\mathcal A_S$ for $R\subseteq S$ |
| $\mathcal P$ | Admissible preparations, interventions, readouts and transformations, with their rules of composition |
| $\mathcal S$ | Physical states, including reference states $\omega$ |
| $\mathcal C$ | Physical constraints, charges, a trace or counting measure and maps for comparing observables and states across configurations |

The word *region* requires some care. Suppose $R$ describes the access available to laboratory $A$ and $S$ describes the joint access available to $A$ and $B$. If every measurement available to $A$ remains available when the laboratories cooperate, we can express this inclusion through an embedding

$$
\iota_{RS}:\mathcal A_R\hookrightarrow\mathcal A_S.
$$

We can thus give a physical meaning to $R\subseteq S$ before we have a notion of spatial containment. Whether these inclusions can be represented by regions of a smooth manifold is a separate question.

## 1.5. Quantum relations

A **quantum relation** consists of the physical possibilities connecting configurations of a quantum system. These include which configurations can be converted into one another, how the corresponding processes compose, which observables can be accessed jointly and which interventions can affect the outcomes of measurements elsewhere in the system.

Consider two laboratories sharing a Bell pair,

$$
|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt 2}.
$$

If both laboratories measure in the computational basis, each obtains a random bit and their outcomes agree with probability one. Can $A$ use this correlation to send a message to $B$?

The reduced state at $B$ is $\rho_B=I/2$. For any trace-preserving quantum channel $\mathcal E_A$ applied by $A$, we have

$$
\operatorname{Tr}_A\!\left[
(\mathcal E_A\otimes\operatorname{id}_B)
(|\Phi^+\rangle\langle\Phi^+|)
\right]=\frac{I}{2}.
$$

Since the statistics of every measurement at $B$ remain unchanged, $B$ cannot infer which channel $A$ chose from measurements on its qubit alone. Conversely, two laboratories initially in a product state may have a noiseless quantum channel at their disposal and can use it to communicate.

The distinction between correlation and causal influence illustrates why we need several kinds of physical data to describe a quantum relation.

| Question | Relevant physical data |
| --- | --- |
| How strongly are the measurement outcomes correlated? | The state and the chosen observables |
| Can an intervention in $A$ affect observations in $B$? | The admissible interventions, dynamics and readouts |
| Which observables can the laboratories access jointly? | The accessible algebras and their embeddings |
| What does it cost to prepare the Bell pair? | The initial resources, permitted operations and their costs |
| How does the entropy change under a perturbation? | The state, physical measure and admissible variations |

## 1.6. The first step towards geometry

Suppose now that $A$ and $B$ start in a product state and want to prepare the same Bell pair. If they have access only to local operations and classical communication, the preparation is impossible, since these operations preserve separability. With a noiseless quantum channel, one use suffices. Laboratory $A$ can prepare a Bell pair locally and transmit one of its qubits to $B$.

Suppose instead that each transmission succeeds independently with probability $\eta$, where $0<\eta\leq 1$, and that the laboratories receive a flag whenever a transmission fails. They can discard the failed pair and repeat the preparation with a fresh pair. If $N$ counts the attempts up to and including the first success, then

$$
\Pr(N=n)=(1-\eta)^{n-1}\eta,
\qquad
C_{AB}=\mathbb E[N]=\frac{1}{\eta}.
$$

The target state is the same for every value of $\eta$, while the expected cost of preparing it depends on the channel connecting the laboratories. We have obtained a number associated with the pair $A,B$ without assigning a position to either laboratory.

For the moment, $C_{AB}$ measures the expected number of channel uses in a specified protocol. To interpret preparation costs as spatial distances, we still need to understand how they behave when we combine processes. For instance, if a third laboratory $C$ can assist in the preparation, under what conditions do the costs satisfy

$$
C_{AB}\leq C_{AC}+C_{CB}\,?
$$

This is where the study of quantum resources begins.
