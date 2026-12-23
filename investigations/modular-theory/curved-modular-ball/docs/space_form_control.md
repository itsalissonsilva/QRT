# An exact curved shared lapse on a round spatial sphere

Consider the conformal vacuum of the free massless Dirac CFT on the Einstein static cylinder $\mathbb R_t\times S^3$, with spatial sectional curvature $k>0$. Choose a cap of proper geodesic radius $0<R<\pi/\sqrt k$ on its time-symmetric slice. The continuum modular Hamiltonian of this particular vacuum and region is known independently of the adjoint-curvature equation. This supplies a curved positive control for the calculation on the inhomogeneous BCC vacuum.

## Vacuum modular lapse

Mapping the cap diamond conformally to the hyperbolic cylinder identifies modular flow with normalized hyperbolic time translation. Let the round sphere radius be $a=1/\sqrt k$, and let $\vartheta=r/a$ and $\vartheta_0=R/a$. The pulled-back normal component at $t=0$ is $a(\cos\vartheta-\cos\vartheta_0)/\sin\vartheta_0$. In laboratory time units the additive constant in the modular Hamiltonian fixes its normalization as a density matrix, while its field-dependent part is

$$
K_B=2\pi\int_B w_{\rm mod} T_{tt}\, dV_h+\mathrm{const},\qquad
w_{\rm mod}(r)=\frac{\cos(\sqrt k\,r)-\cos(\sqrt k\,R)}{\sqrt k\sin(\sqrt k\,R)} .
$$

The value at the edge is zero, and the outward unit-normal derivative there is $-1$. These conditions follow directly from the displayed modular expression, with $2\pi$ outside the lapse. The original source obtains the cap stress-tensor weight in Eq. (18) by the coordinate transformations in Eqs. (13)–(17). Here the Dirac CFT supplies a concrete choice of field. [Herzog, *Universal Thermal Corrections to Entanglement Entropy for Conformal Field Theories on Spheres*, Sec. 2](https://arxiv.org/pdf/1407.1358#page=5)

## Independent adjoint calculation

Write $c(r)=\cos(\sqrt k\,r)$. The round-sphere identity $\nabla_i\nabla_j c=-kc h_{ij}$ follows by restricting an ambient linear coordinate to the sphere, or directly from its polar metric. In three space dimensions $\Delta c=-3kc$ and $\operatorname{Ric}=2kh$. Applying $L_h^*w=\nabla^2w-(\Delta w)h-w\operatorname{Ric}$ to the modular lapse therefore yields

$$
L_h^* w_{\rm mod}=2\sqrt k\cot(\sqrt k\,R)\,h.
$$

The traceless residual vanishes throughout the cap for every allowed radius. A hemisphere gives a homogeneous adjoint potential with zero right-hand side and nonzero boundary gradient. For the small convex caps used in perturbative comparisons, $\lambda_{\rm mod}=2/R-2kR/3+O(k^2R^3)$.

At fixed proper radius, letting $w_0=(R^2-r^2)/(2R)$ gives the leading curvature correction in modular normalization,

$$
w_{\rm mod}= w_0+\frac{k}{24R}(R^2-r^2)^2+O(k^2R^5).
$$

The BCC numerical trace solver uses the independently fixed geometric source $\lambda=2/R$. Away from a hemisphere, the same round-sphere solution with that normalization is $w_{\rm src}=w_{\rm mod}\tan(\sqrt kR)/(\sqrt kR)$. Its first correction is $k(R^2-r^2)(5R^2-r^2)/(24R)$. This agrees with the isotropic part of the geometric small-ball expansion when the spatial scalar curvature is $6k$. The two coefficients encode the same exact profile under different normalizations. This exact continuum control uses a conformal vacuum on a constant-curvature space, whereas the BCC experiment computes a separate vacuum on a spatially inhomogeneous background.
