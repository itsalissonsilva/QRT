# Normalization and sign ledger

| Quantity | Final convention | Check / implication |
|---|---|---|
| Tensor price | c_U log₂F_U | c_U is length calibration, not statistical λ |
| Entropy | −τ_phys(ρ logρ), natural log | Dimensionless with k_B=1 |
| State modular Hamiltonian | K=−logσ | Dimensionless; scalar constants drop on normalized tangents |
| Standard modular generator | −logΔ=L_K−R_K in matrix standard form | Not K and not arbitrary reduced-log subtraction |
| Half-sided convention | Δ_M^{it}NΔ_M^{−it}⊂N for t≤0 | P=(2π)^−1 closure(logΔ_N−logΔ_M)≥0 |
| Affine group | U(a)=exp(iaP) | Δ_M^{it}U(a)Δ_M^{−it}=U(e^{−2πt}a), J_NJ_M=U(2) |
| Steiner volumes | Vol_d(P+tB)=Σκ_(d−j)V_j t^(d−j), κ₂=π | Codimension-two normal cone coefficient (π−θ)/(2π) |
| Regge bulk | Q_curv=Σ_int ε_h H^(d−2)|_h | Scalar measure is 2Q_curv |
| Boundary bending | ψ_h=π−Σθ, outward H | ∫R+2∫H corresponds to twice bulk-plus-boundary deficit sum |
| Weighted spectral functional | S_spec[w]=(2π)^−1∫w dQ_curv | Smooth limit (4π)^−1∫wR dV; geometric functional, not entropy |
| Flat ball lapse | w_B=(ℓ²−r²)/(2ℓ) | w=0 and outward derivative −1 |
| Mean curvature | H=div_boundary ν | Euclidean sphere H=(n−1)/ℓ |
| Fixed-volume response, spatial n=3 | δA=−2πδS_spec[w_B] | Full response has +(2/ℓ)δV on area side |
| Charge area | δQ_G=κδA, δS_G=λδQ_G | η=λκ |
| Central equation | δ〈K_B〉=2πηδS_spec[w_B] | Comes from δS_G+δS_M=0 and fixed volume |
| Matter stress response | δ〈K_B〉=(2π/ℏ)∫w_BδT_uu + remainder | K is dimensionless; no extra 2π |
| Gauss | R(3)+K²−KijKij=2G_uu | At flat time-symmetric reference δR(3)=2δG_uu |
| Einstein normalization | η=1/(4ℏG) | 2π/(ℏη)=8πG |
| Kernel mass | 4πℓ⁴/15 | Errors must be o(ℓ⁴) before normalization |
| Kernel moment | mean(x_ix_j)=ℓ²δij/7 | Smooth scalar mean F+ℓ²ΔF/14+O(ℓ⁴) |
| Proper-time integral | J=∫_ε^∞s^−2e^−m²s ds | Same supplied covariant operator and regulator |
| Euclidean R coefficient | c_R=−ℏ(1−6ξ_R)J/(192π²)=−1/(16πG_ind) | Audited action convention |
| Induced area coefficient | η_ind=(1−6ξ_R)J/(48π) | G_ind^−1=ℏ(1−6ξ_R)J/(12π) |
| Nonminimal contact | −ξ_RJ/(8π) | Adds to ordinary J/(48π); sum vanishes at ξ_R=1/6 |

The exact five-defect expansion is in proofs/gravitational_equilibrium.md. Its general-domain right side includes \(2\eta\delta V/\ell\); deleting that term is justified only on the fixed-volume tangent. The four meanings of G remain distinct physical definitions until matched in one model.

