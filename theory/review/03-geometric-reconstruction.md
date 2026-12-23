# How do we recover dimension, angles and volumes from distances?

*Quantum Relational Theory · Review note 03*

## 3.1. Reconstructing the scalar product

In [note 02](02-how-do-resource-costs-give-rise-to-a-metric.md) we obtained three distances from the expected costs of establishing Bell pairs between laboratories,

$$
\ell_{AB}=3\xi,\qquad \ell_{AC}=4\xi,\qquad \ell_{BC}=5\xi,
$$

where $\xi$ is the length assigned to one transmission attempt. From the three distances we could already tell that the angle at $A$ was a right angle. We used the Pythagorean theorem in reverse, inferring a property of two directions from the lengths of three segments.

We can extend this argument to any number of laboratories. Suppose we know all the calibrated distances $\ell_{ij}$ between $m+1$ laboratories labelled $0,\ldots,m$. We would like to find out whether there are points $x_0,\ldots,x_m$ in some Euclidean space such that

$$
\|x_i-x_j\|=\ell_{ij}.
$$

We leave the dimension of the space unspecified. If such a realization exists, we can choose $x_0$ as the origin and introduce the edge vectors $v_i=x_i-x_0$. Expanding the squared distance between two endpoints gives

$$
\ell_{ij}^2
=\|v_i-v_j\|^2
=\ell_{0i}^2+\ell_{0j}^2-2v_i\cdot v_j.
$$

All the terms except the scalar product are known. Solving for it gives the **Gram matrix** of the edge vectors,

$$
\boxed{G_{ij}=\frac{\ell_{0i}^2+\ell_{0j}^2-\ell_{ij}^2}{2}},
\qquad 1\leq i,j\leq m.
$$

The diagonal entries give the squared lengths of the edges issuing from the origin. The off-diagonal entries tell us how much each edge points along the others. We can compute the candidate matrix before we know whether the vectors exist.

## 3.2. How many independent directions do we need?

If $G$ comes from Euclidean vectors, then for every real column vector $a$,

$$
a^\mathsf{T}Ga
=\sum_{i,j}a_i a_j\,v_i\cdot v_j
=\left\|\sum_i a_i v_i\right\|^2\geq 0.
$$

Consequently $G$ must be positive semidefinite. Conversely, suppose $G$ has no negative eigenvalues and exactly $r$ positive ones. Keeping the positive eigenvalues in a diagonal matrix $\Lambda_r$ and the corresponding orthonormal eigenvectors in the columns of $U_r$, we have

$$
G=U_r\Lambda_r U_r^\mathsf{T}=X^\mathsf{T}X,
\qquad X=\Lambda_r^{1/2}U_r^\mathsf{T}.
$$

The columns of $X$ are vectors in $\mathbb R^r$. Taking $x_0=0$ and $x_i$ equal to column $i$, we recover the measured distances because

$$
\|x_i-x_j\|^2=G_{ii}+G_{jj}-2G_{ij}=\ell_{ij}^2.
$$

No smaller Euclidean space can contain the configuration, since the rank of a Gram matrix equals the number of independent vectors in its span. We have therefore obtained both an existence test and a dimension formula,

$$
\boxed{\text{Euclidean realization}\iff G\succeq 0,
\qquad d_{\min}=\operatorname{rank}G\quad\text{when }G\succeq0.}
$$

Changing the origin leaves the span of the differences unchanged. The coordinates can also be rotated, reflected or translated without changing any distance. These are the only ambiguities within the minimal Euclidean space.

For $r=m$ the points are affinely independent and form a nondegenerate $m$-simplex. For $r<m$ they lie in a lower-dimensional affine subspace. A negative eigenvalue rules out a Euclidean realization in every dimension, since adding coordinates cannot make a squared norm negative.

### The three terminals and the central station

Taking $A$ as the origin and ordering the remaining terminals as $B,C$, we find

$$
G_A=\xi^2
\begin{pmatrix}
9 & (9+16-25)/2\\
(9+16-25)/2 & 16
\end{pmatrix}
=\xi^2\begin{pmatrix}9&0\\0&16\end{pmatrix}.
$$

Both eigenvalues are positive, so the three terminals span a plane. One possible choice of coordinates is $A=(0,0)$, $B=(3\xi,0)$ and $C=(0,4\xi)$.

Now include the central station $H$ from note 02, whose distances to $A,B,C$ are $\xi,2\xi,3\xi$. Taking $H$ as the origin gives

$$
G_H=\xi^2
\begin{pmatrix}
1&-2&-3\\
-2&4&-6\\
-3&-6&9
\end{pmatrix},
\qquad
\det G_H=-144\xi^6.
$$

The negative determinant implies a negative eigenvalue. These four points satisfy every triangle inequality, yet their six distances cannot be realized simultaneously in Euclidean space. The matrix has rank three, which explains why we must check positivity before interpreting rank as a dimension.

## 3.3. Angles and the local metric

For two nonzero edges issuing from the origin, the angle $\theta_{i0j}$ follows from the normalized scalar product,

$$
\boxed{
\cos\theta_{i0j}
=\frac{G_{ij}}{\sqrt{G_{ii}G_{jj}}}
=\frac{\ell_{0i}^2+\ell_{0j}^2-\ell_{ij}^2}
{2\ell_{0i}\ell_{0j}}.}
$$

Choosing each vertex in turn as the origin gives all the vertex angles. For the three terminals,

$$
\angle BAC=90^\circ,\qquad
\angle ABC=\arccos(3/5)\simeq53.13^\circ,\qquad
\angle ACB=\arccos(4/5)\simeq36.87^\circ.
$$

For a nondegenerate simplex the same matrix gives the metric throughout its flat interior. Write a point in the simplex as

$$
x=x_0+\sum_{i=1}^m u^i v_i,
\qquad u^i\geq0,\qquad \sum_i u^i\leq1.
$$

A displacement $dx=\sum_i v_i\,du^i$ has squared length

$$
\boxed{ds^2=\sum_{i,j=1}^m G_{ij}\,du^i du^j.}
$$

In these dimensionless coordinates the components of the spatial metric are precisely $G_{ij}$. The distances fix the shape of the simplex once we choose a flat Euclidean interior. Measurements at finitely many vertices alone cannot determine how an arbitrary curved metric varies between them.

## 3.4. Areas and volumes

The metric gives the Euclidean volume element $\sqrt{\det G}\,du^1\cdots du^m$. Since $G$ is constant and the coordinate region $u^i\geq0$, $\sum_i u^i\leq1$ has volume $1/m!$, integration gives

$$
\boxed{V_m=\frac{\sqrt{\det G}}{m!}.}
$$

Equivalently, the edge vectors span a parallelepiped in three dimensions, or a parallelotope in general, whose squared volume is $\det G$. The simplex occupies a fraction $1/m!$ of this volume.

For a triangle the formula becomes

$$
A=\frac12\sqrt{G_{11}G_{22}-G_{12}^2}
=\frac12\ell_{01}\ell_{02}\sin\theta_{102}.
$$

For the three terminals we obtain $A_{ABC}=\sqrt{9\cdot16}\,\xi^2/2=6\xi^2$. To compute the volume of any face, we repeat the construction using only its vertices. If the $m+1$ points span fewer than $m$ dimensions, the $m$-volume vanishes, although lower-dimensional faces can still have positive volume.

## 3.5. A fourth terminal and the volume of a tetrahedron

Keep $H$ as the station that assists in preparing the pairs and add a fourth terminal $D$ with transmission probability $\eta_D=1/2$. We include only the terminals as vertices. As in note 02, each successful link costs $r_i=1/\eta_i$ attempts on average, and $\ell_{ij}=\xi(r_i+r_j)$ for distinct terminals. The four costs are now $(1,2,3,2)$, so the three new distances are

$$
\ell_{AD}=3\xi,\qquad \ell_{BD}=4\xi,\qquad \ell_{CD}=5\xi.
$$

Using $A$ as the origin and ordering the vectors as $AB,AC,AD$, we obtain

$$
G_A=\xi^2
\begin{pmatrix}
9&0&1\\
0&16&0\\
1&0&9
\end{pmatrix}.
$$

The eigenvalues are $8\xi^2$, $10\xi^2$ and $16\xi^2$. All three are positive, so the distances require a third independent direction. The tetrahedron has volume

$$
V_3=\frac{\sqrt{8\cdot10\cdot16}}{6}\xi^3
=\boxed{\frac{8\sqrt5}{3}\xi^3}.
$$

We can check the result by reconstructing $D$ directly. Choose $AB$ and $AC$ along the first two axes and write $D=\xi(x,y,z)$. The third column of $G_A$ gives

$$
3x=1,\qquad 4y=0,\qquad x^2+y^2+z^2=9.
$$

Thus $D=\xi(1/3,0,\pm4\sqrt5/3)$. The two signs correspond to reflections across the base. The height above the base is $h=4\sqrt5\,\xi/3$, so $A_{ABC}h/3$ gives the same volume.

## 3.6. The angle between two faces

When we join tetrahedra around a common edge, we need the interior angle between the faces meeting along that edge. To measure this **dihedral angle**, cut the tetrahedron by a plane perpendicular to the edge through an interior point of the edge. The two faces intersect that plane along rays whose angle is the one we seek.

For the edge $AC$, let $u=B-A$, $v=D-A$ and $w=C-A$. Removing the components of $u$ and $v$ parallel to $w$ gives the two directions in the perpendicular plane,

$$
u_\perp=u-\frac{u\cdot w}{w\cdot w}w,
\qquad
v_\perp=v-\frac{v\cdot w}{w\cdot w}w.
$$

Their scalar product and squared lengths are determined entirely by the Gram matrix. In the ordering $AB,AC,AD$ we obtain

$$
\cos\phi_{AC}=
\frac{G_{13}-G_{12}G_{23}/G_{22}}
{\sqrt{(G_{11}-G_{12}^2/G_{22})(G_{33}-G_{23}^2/G_{22})}}.
$$

In our example $AB$ and $AD$ are already perpendicular to $AC$, so the dihedral angle equals $\angle BAD$,

$$
\phi_{AC}=\arccos(1/9)\simeq83.62^\circ.
$$

### How a dimension disappears

As a geometric experiment, hold five of the six distances fixed and vary only $b=\ell_{BD}/\xi$. This varies the angle between the two rigid faces $ABC$ and $ACD$ while keeping their common edge fixed. The original network with independent links supplies the case $b=4$. We make no assumption that the same network realizes the other values.

Only $G_{13}=G_{31}$ changes, becoming $\xi^2(9-b^2/2)$. Consequently,

$$
\cos\phi_{AC}=1-\frac{b^2}{18},
\qquad h=3\xi\sin\phi_{AC},
\qquad V_3=6\xi^3\sin\phi_{AC}.
$$

At $b=3\sqrt2$ the faces meet at a right angle and the volume reaches its maximum. At $b=6$ the faces lie on opposite sides of $AC$ in the same plane. The volume vanishes, the rank falls to two and all four points remain distinct. Both faces still have area $6\xi^2$.

## 3.7. What dimension have we recovered?

We have recovered the minimum Euclidean dimension needed to represent a particular finite set of measured distances. Three noncollinear laboratories span a plane even if they belong to a much larger three-dimensional system. A single tetrahedron likewise establishes the need for three directions in its Euclidean realization. Determining the dimension of a continuum requires a family of regions and a prescription for comparing them as the scale changes.

The calibration affects different observables in different ways. Multiplying all lengths by $t>0$ multiplies $G$ by $t^2$, leaving its rank and all angles unchanged. Areas scale by $t^2$ and three-dimensional volumes by $t^3$. This is why the relative preparation costs can determine the shape before we have fixed an absolute unit of length.

The next geometric question concerns the dihedral angles. If several flat tetrahedra agree on their shared faces, what can we learn from the sum of their angles around an interior edge?

*Manuscript reference.* The [metric reconstruction proposition](../../manuscripts/geometry-of-relationships/source/sections/s3_geometry.tex) and its [proof](../proofs/spectral_geometry_and_curvature.md) give the local construction used here.
