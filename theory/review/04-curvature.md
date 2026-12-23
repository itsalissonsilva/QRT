# How do local geometries combine into a curved space?

*Quantum Relational Theory · Review note 04*

## 4.1. Joining two regions

In [note 03](03-geometric-reconstruction.md) we reconstructed a Euclidean tetrahedron from six distances. Inside the tetrahedron the Gram matrix gives a constant metric, so its Riemann curvature tensor vanishes. How can we obtain a curved space by joining regions that are individually flat?

Consider two tetrahedra $ABCD$ and $ABCE$ that share the triangular face $ABC$. Each region has its own spectral point and calibration, so the length assigned to $AB$ in a region $U$ is

$$
\ell_{AB}^{(U)}=c_U\log_2 F_U(D_{AB}(2)).
$$

For the two descriptions of the common face to agree, we require

$$
\ell_{AB}^{(U)}=\ell_{AB}^{(V)},\qquad
\ell_{AC}^{(U)}=\ell_{AC}^{(V)},\qquad
\ell_{BC}^{(U)}=\ell_{BC}^{(V)}.
$$

These equalities determine the same triangle up to a rigid motion or reflection. We can therefore identify the two copies of the face point by point, preserving the length of every path in it. The inner distance between two points of the resulting space is the infimum of the lengths of paths joining them, computed piece by piece in the tetrahedra they traverse.

The calibrated lengths tell us the shape of each tetrahedron. We must also specify which vertices and faces of different tetrahedra represent the same physical data. In QRT we would look for these identifications in the overlaps of the regions of access. A collection of six prices for each tetrahedron alone leaves the pattern of overlaps undetermined.

Near an interior point of the common face we can place the two tetrahedra on opposite sides of the same plane. A sufficiently small neighbourhood is then Euclidean. A different situation arises when we follow a sequence of faces all the way around an edge.

## 4.2. Curvature in two dimensions

Consider first a surface made of equilateral triangles of side $a$. Each triangle contributes an angle $\pi/3$ at a vertex. If $n$ triangles meet cyclically at an interior vertex $p$, the total angle is $n\pi/3$.

Draw a small circle of intrinsic radius $r$ centred at $p$. Choose $r$ small enough that the circle stays inside the incident triangles. Each triangle contributes an arc of length $r\pi/3$, so the circumference is

$$
C(r)=r\sum_{i=1}^n\theta_i=\frac{n\pi r}{3}.
$$

For six triangles we recover $2\pi r$. For five triangles the circumference is shorter by $\pi r/3$, while for seven it is longer by the same amount. An observer measuring distances along the surface can distinguish the three cases without seeing how the surface is embedded in any surrounding space.

The **angle deficit** is

$$
\boxed{\epsilon_p=2\pi-\sum_{i=1}^n\theta_i
=2\pi-\frac{C(r)}{r}.}
$$

It measures the integrated Gaussian curvature concentrated at the vertex. We can also measure it by parallel transport. Cut the surface along a radial segment and unfold the triangles into the plane. A vector carried parallel to itself keeps a constant direction in the unfolded triangles. When we identify the two sides of the cut again, the vector returns rotated by the deficit, up to the orientation of the circuit and multiples of $2\pi$. This rotation is the holonomy around the vertex.

## 4.3. From vertices to edges

In three dimensions consider an interior edge $e$ and take a small section perpendicular to it through a point away from its endpoints. Each incident tetrahedron cuts out a planar sector. Its opening angle is precisely the interior dihedral angle $\theta_{eT}$ calculated in note 03.

If the tetrahedra form a single cycle around the edge, we have the same problem as before. The **Regge deficit** is

$$
\boxed{\epsilon_e=2\pi-\sum_{T\supset e}\theta_{eT}.}
$$

Parallel transport around a small loop linking the edge fixes the component of a vector parallel to the edge and rotates its perpendicular component by the oriented deficit. A positive deficit gives a shorter transverse circumference than in flat space and a negative deficit gives a longer one. A zero deficit makes the neighbourhood of an interior point of that edge locally Euclidean.

The dimension of the set carrying the curvature follows from the two-dimensional transverse section. In a piecewise flat $d$-manifold this set consists of $(d-2)$-dimensional faces, called *hinges*. In two dimensions these are vertices, in three dimensions edges and in four Euclidean dimensions triangles.

### The tetrahedron from note 03

Our original tetrahedron had edge lengths

$$
\ell_{AC}=4\xi,\quad
\ell_{AB}=\ell_{AD}=3\xi,\quad
\ell_{CB}=\ell_{CD}=5\xi,\quad
\ell_{BD}=4\xi.
$$

Both faces containing $AC$ are congruent $3$–$4$–$5$ triangles. We can therefore take $n$ copies of this tetrahedron and form a cycle around $AC$. More explicitly, call the other vertices $B_1,\ldots,B_n$ and take $T_i=ACB_iB_{i+1}$ with $B_{n+1}=B_1$. Adjacent tetrahedra agree on the face $ACB_{i+1}$.

Since $AB_i$ and $AB_{i+1}$ are both perpendicular to $AC$, the dihedral angle follows from the triangle $AB_iB_{i+1}$,

$$
\cos\theta=\frac{3^2+3^2-4^2}{2\cdot3\cdot3}
=\frac19,\qquad
\theta=\arccos(1/9)\simeq83.6206^\circ.
$$

For four tetrahedra,

$$
\epsilon_{AC}=2\pi-4\arccos(1/9)
\simeq0.44536\ \mathrm{rad}\simeq25.52^\circ.
$$

For five tetrahedra,

$$
\epsilon_{AC}=2\pi-5\arccos(1/9)
\simeq-1.01409\ \mathrm{rad}\simeq-58.10^\circ.
$$

We changed the number of incident tetrahedra while keeping all six lengths of each copy fixed. The sign of the curvature changed. The two cycles are geometric constructions from the same local data. Establishing which cycle a physical system realizes requires independent information about its overlaps.

We can also keep four tetrahedra and change only the common value $\ell_{B_iB_{i+1}}=b\xi$ on the outer edges. Then

$$
\epsilon_{AC}(b)=2\pi-4\arccos(1-b^2/18).
$$

The deficit vanishes at $b=3\sqrt 2$. At this value the four dihedral angles are right angles, and each tetrahedron still has volume $6\xi^3$. A flat neighbourhood around the edge is quite different from the flattened tetrahedron of note 03, whose volume vanished at $b=6$.

## 4.4. From a rotation to scalar curvature

An angle tells us how much a vector rotates on going around an edge. To add the contributions of different edges to the integrated scalar curvature, we must account for the length over which each deficit extends.

Near an interior point of an edge the geometry is locally a two-dimensional cone times a line segment. For a smooth approximation of this product the only nonzero sectional curvature is in the transverse plane. With the convention that a round sphere has positive curvature, the scalar curvature is twice this sectional curvature. Integrating over the transverse disk gives twice the angle deficit. Integrating along an edge segment of length $L$ then gives $2L\epsilon_e$.

In three dimensions the interior [Regge curvature](https://arxiv.org/abs/gr-qc/9708011) in the normalization of QRT is therefore

$$
\boxed{Q_{\mathrm{curv}}(K)=\sum_{e\ \mathrm{interior}}\ell_e\epsilon_e.}
$$

This is the discrete counterpart of $\tfrac12\int R^{(3)}\,dV$. In the four-tetrahedron example the contribution of $AC$ is $4\xi(0.44536)\simeq1.78146\xi$. The units are length, as required since $R^{(3)}$ has units of inverse length squared and $dV$ has units of length cubed.

For an edge on the boundary, a transverse section through a smooth flat boundary would be a half disk. The corresponding angle is

$$
\psi_e=\pi-\sum_{T\supset e}\theta_{eT}.
$$

It measures the bending of the boundary. A single Euclidean tetrahedron has a bent boundary and zero interior curvature. We keep the two contributions separate.

## 4.5. How the quantum prices enter the curvature

For each tetrahedron $T$ we form the Gram matrix $G_T$ from its calibrated pair prices. The projection formula in note 03 gives its dihedral angles. Thus, writing $p_e^{(T)}=\log_2 F_T(D_e(2))$, the entire calculation at an interior edge reads

$$
Q_e=c_T p_e^{(T)}
\left[2\pi-\sum_{T'\supset e}\theta_{eT'}(G_{T'})\right],
\qquad T\supset e.
$$

Agreement on overlaps makes the first factor independent of which incident tetrahedron we choose. The expression is nonlinear in the prices, even though each length is proportional to its own price.

### An equivalent expression using intrinsic volumes

There is a second way to obtain the same sum in three dimensions. For an edge $e$, a triangular face $f$ and a tetrahedron $T$, the first intrinsic volume $V_1$ is given by

$$
V_1(e)=\ell_e,\qquad
V_1(f)=\frac12\sum_{e\subset f}\ell_e,\qquad
V_1(T)=\frac1{2\pi}\sum_{e\subset T}\ell_e(\pi-\theta_{eT}).
$$

These three quantities all have units of length. In the alternating sum

$$
2\pi\left(\sum_T V_1(T)-\sum_f V_1(f)+\sum_e\ell_e\right)
$$

an interior edge incident on $n$ tetrahedra also belongs to $n$ triangular faces. Its coefficient is therefore

$$
n\pi-\sum_{T\supset e}\theta_{eT}-n\pi+2\pi=\epsilon_e.
$$

At a boundary edge there is one more incident face than tetrahedron, leaving $\psi_e$ instead. For a triangulated three-manifold with boundary we obtain the exact identity

$$
\boxed{
Q_{\mathrm{curv}}=
2\pi\left(\sum_T V_1(T)-\sum_f V_1(f)+\sum_e\ell_e\right)
-\sum_{e\subset\partial K}\ell_e\psi_e.}
$$

Could we replace each $V_1$ by the calibrated price of sharing a coherent bit among the corresponding vertices? This requires an additional physical equality. For the central station model of note 02, the price of sharing the bit among three terminals is $\xi(r_i+r_j+r_k)$, exactly half the perimeter of their triangle. For a nondegenerate tetrahedron with the same pricing rule, the four-terminal price exceeds $V_1(T)$ by $\xi\sum_i r_i\Omega_i/(2\pi)$, where $\Omega_i$ is the solid angle at vertex $i$. The [manuscript's tetrahedral calculation](../../manuscripts/geometry-of-relationships/source/sections/s5_curvature.tex) derives this difference by collecting the edge terms at each vertex. The reconstruction from pair prices remains valid in this example.

## 4.6. The continuum limit

To compare curvature in different parts of a region $B$, let $w$ be a continuous weight. Since the deficit is distributed uniformly along an edge, we define

$$
\mathcal C_{\mathrm{spec}}[w]
=\frac1{2\pi}\sum_{e\ \mathrm{interior}}\epsilon_e
\int_{e\cap B}w\,ds.
$$

If the region cuts an edge, only the part inside $B$ contributes. Taking $w=1$ over the whole complex recovers $Q_{\mathrm{curv}}/(2\pi)$.

For controlled piecewise flat approximations to a fixed smooth metric, the [curvature convergence theorem of Cheeger, Müller and Schrader](https://www.cs.jhu.edu/~misha/Fall09/Cheeger84.pdf) gives, in the interior,

$$
\boxed{\mathcal C_{\mathrm{spec}}[w]\longrightarrow
\frac1{4\pi}\int_B w R^{(3)}\,dV.}
$$

Here we take a continuous test function supported in the interior, or a region with a suitable boundary for the limit. The triangulations must approximate the same smooth geometry as the largest edge tends to zero, with a uniform bound preventing the simplices from becoming arbitrarily thin. Simply adding more laboratories gives no such guarantee. Establishing these conditions for the resource data of a microscopic model is a separate problem.

## 4.7. How curvature changes the area of a ball

The weighted sum becomes useful when we ask how the boundary area of a region changes under a small deformation of its geometry. Consider a ball $B$ of radius $\ell$ in flat three-dimensional space and let $r$ denote distance from its centre. Define

$$
w_B(r)=\frac{\ell^2-r^2}{2\ell}.
$$

The choice follows from the geometry of the ball. For a metric variation $\gamma_{ij}=\delta h_{ij}$ about the flat metric, the linearized scalar curvature is

$$
\delta R^{(3)}=\partial_i\partial_j\gamma_{ij}
-\Delta\operatorname{tr}\gamma.
$$

Integrating twice by parts moves the two derivatives onto $w_B$. The quadratic function has $\partial_i\partial_j w_B=-\delta_{ij}/\ell$ and $\Delta w_B=-3/\ell$, so the interior term is proportional to the volume variation. On the boundary $w_B=0$ and its outward normal derivative is $-1$, which leaves the tangential trace of the metric variation. Explicitly, for a fixed coordinate ball,

$$
\int_B w_B\,\delta R^{(3)}\,dV
=\frac{2}{\ell}\int_B\operatorname{tr}\gamma\,dV
-\int_{\partial B}\operatorname{tr}_{\partial B}\gamma\,dA
=\frac4\ell\,\delta V-2\delta A.
$$

A normal displacement of the boundary contributes to area and volume in the ratio $2/\ell$, so the same combination cancels that displacement. At fixed volume,

$$
\boxed{\left.\delta A\right|_V
=-\frac12\int_B w_B\,\delta R^{(3)}\,dV.}
$$

For example, a spatially constant increase $\delta R^{(3)}$ gives $\delta A|_V=-2\pi\ell^4\delta R^{(3)}/15$. The weight also tells us that an equal integrated change in curvature affects the area more near the centre than near the boundary.

If the first variations of the discrete curvature measures converge as well, the same result can be written

$$
\boxed{\left.\delta A\right|_V=-2\pi\,\delta\mathcal C_{\mathrm{spec}}[w_B].}
$$

This last step needs convergence of the variations in addition to convergence of the curvature itself. The area formula is a first-order result about a flat reference ball. It uses no gravitational field equation or entropy postulate.

So far we have reconstructed a spatial geometry. We have yet to establish which interventions can influence which measurements, or how physical time enters the description. In note 05 we will turn to those questions and examine why the same function $w_B$ appears in the modular flow of a causal diamond in a conformal vacuum.

*Further reading.* [Geometric deformation and curvature in QRT](../../manuscripts/geometry-of-relationships/source/sections/s5_curvature.tex) and the [spectral geometry proofs](../proofs/spectral_geometry_and_curvature.md) give the hypotheses and generalizations of the identities used here.
