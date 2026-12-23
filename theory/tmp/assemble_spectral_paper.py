"""One-time authoring helper; resulting TeX is standalone and editable."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
proof=(ROOT/'proofs/spectral_geometry_and_curvature.md').read_text(encoding='utf-8')

intro=r'''\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs,longtable}
\usepackage[T1]{fontenc}
\usepackage{hyperref}
\usepackage{microtype}
\newcommand{\status}[1]{\textsf{[#1]}}
\setlength{\emergencystretch}{2em}
\title{Curvature and Local Geometry in the Asymptotic Spectrum of Quantum Resources}
\author{}
\date{28 November 2026}
\begin{document}
\maketitle
\begin{abstract}
\status{D,L,C} Genuine asymptotic tensor spectra provide a precise setting for geometric resource evaluations, but a numerical distance or a cut average need not extend to a spectral point. We consolidate an exact criterion for prescribed shared-label values, the normalization required when regions change, and the distinction between a local calibrated atlas and one global resource-price system. A connected communication apparatus realizes compatible genuine local triangles while its measured distant-pair costs violate a necessary spectral four-point inequality. We then prove, with explicit normal-cone constants and hinge-link hypotheses, the alternating intrinsic-volume formula for Regge curvature in every dimension. Its three-dimensional specialization is linear in calibrated shared-label prices; higher-dimensional versions use nonlinear reconstructed volumes. Finally, the scalar-curvature adjoint yields a weighted area--volume response, a flat-domain ball characterization and exact curved and one-dimensional countercontrols. Continuum and first-variation limits are separate assumptions. These results organize a conditional geometry framework and its obstructions; they do not derive a microscopic gravitational phase or a physical action from the spectral axioms.
\end{abstract}

\section{Introduction and contribution}

\status{D,L} A resource geometry must answer two different questions. Which transformations determine the order on its resources, and which measurements turn that order into geometric data? The asymptotic spectrum answers a mathematical version of the first question: it studies normalized monotone homomorphisms of a preordered semiring. It does not, by its definition, identify the resulting numbers with distance, entropy or action. The distinction is especially consequential for tensors. Their direct sum is a simultaneous coherent block construction at every party. An average over classical alternatives, a serial composition of channels and a noisy transmission experiment use different operations. One cannot transfer a spectral theorem among these settings merely because all produce positive scalar quantities.

\status{L} Recent work makes the geometric question much sharper. The Euclidean-spectrum theorem supplies compatible tensor prices for indices placed in a real Hilbert space, over every field, and identifies the price of a shared label with the first intrinsic volume of its convex hull \cite{EG2026}. Strassen's extension theory gives a way to ask whether prescribed evaluations on a generated resource sector admit a full spectral point \cite{WigdersonZuiddam2025}. The upper quantum functionals for noncrossing bipartitions provide a constructive complex-tensor class \cite{VranaZuiddam2026}. These are substantial imported results. The present paper uses them with their stated hypotheses rather than replacing them by metric intuition or by averages of flattening ranks.

\status{D,C} The first organizing result is an exact polynomial-preorder criterion. Shared-label values determine every polynomial resource built from those labels, but the criterion must test the restrictions inherited from the ambient tensor semiring. Merely treating the labels as free algebraic generators loses these relations. Once a point and a physical calibration are independently given, pair prices can determine a Euclidean simplex through its Gram matrix. This finite reconstruction has a clear boundary: recognizing a distance table does not prove the full shared-label condition, and neither condition chooses a unique point on arbitrary tensors. We keep these distinctions throughout.

\status{D,L} The second issue is regional normalization. Adding unused parties preserves tensor multiplication and restriction, but it does not preserve coherent direct sum. Ordinary contravariance of a semiring spectrum therefore does not apply directly. The appropriate restriction raises the padded evaluation to a specific power, proved by a type-block argument in the Euclidean-spectrum work. Its physical scale transforms by the reciprocal normalization mechanism so that the actual price remains unchanged. This permits an honest local atlas while exposing the failure of one fixed finite-party normalization to represent an unbounded geometry. A directed family and its completion require their own compatibility and regularity assumptions.

\status{R,D,O} The distinction is operationally visible in a small connected apparatus. Three-terminal hub services have genuine noncrossing completions with the complete triangle generator data. Adjacent hubs may share actual bus factors, preserving the full overlap algebra rather than copying a classical label. The resulting triangles form a connected intrinsic strip. Nevertheless, routing and nested-cut lower bounds fix distant-pair costs that cannot be the wire prices of any single ordinary spectral point. This is a same-apparatus separation of local genuine geometry and global communication pricing. It neither disproves the Euclidean-spectrum theorem nor invents a different tariff to fit it: the reconstructed intrinsic metric and the measured graph service are different global objects.

\status{D,L} Curvature introduces a further distinction. The alternating simplex expression is a geometric valuation, not a tensor-semiring operation. Classical normal-cone geometry and Regge calculus already determine its content \cite{Tropp2018Convex,Regge1961,CheegerMullerSchrader1984}. We give the finite derivation in general dimension because the boundary coefficient, the scalar-curvature factor of two and nonmanifold links are material to its interpretation. In dimension three its first intrinsic volumes can be genuine calibrated shared-label prices. In higher dimensions the same geometric identity remains valid but requires higher intrinsic volumes reconstructed nonlinearly. A linear price/action identification would contradict their different dilation degrees.

\status{D,L,C} The final step is variational. An independently realized curvature measure can be paired with a weight. Integration by parts then relates the scalar-curvature adjoint to boundary area and enclosed volume. The familiar quadratic weight on a flat ball satisfies the required bulk and boundary equations; their full tensor form also characterizes the ball among bounded connected flat domains. This geometric content has established critical-metric and causal-diamond antecedents \cite{MiaoTam2008,JacobsonVisser2019}. Our purpose is to state exactly when it admits the spectral-curvature representation. Weak convergence of a sequence of curvature measures is not enough: differentiating a physical family and shrinking a region require additional control.

\status{D,L,C} The canonical labels I, II, III and IX refer, respectively, to genuine spectral reconstruction, regional compatibility, spectral curvature and weighted geometric response. They identify a short dependency chain rather than four claims of historical priority. We distinguish proved deductions (D), verified imported mathematics (L), physical postulates (P), conditional physical implications (C), specified realizations (R), finite computational evidence (N), obstructions (O) and hypotheses (H). A physical realization means a declared mathematical apparatus and operation class, not a report of a laboratory experiment. Every conclusion below is restricted to its stated objects, fields, access rules, calibration and variation domain.

\status{H} Nothing in this organization establishes that an arbitrary quantum system selects a unique spectral point, that local higher-party choices descend globally, or that the same microscopic model realizes a curved three-dimensional measure and a relativistic modular vacuum. These remain physical gaps. Naming them makes the positive statements useful: the finite theorems can be checked without asserting the stronger emergence programme, and a proposed realization has explicit criteria against which it can fail.
'''

mathmap={
 'Δ':r'\Delta','Σ':r'\sum','γ':r'\gamma','δ':r'\delta','ε':r'\epsilon',
 'η':r'\eta','θ':r'\theta','ι':r'\iota','κ':r'\kappa','μ':r'\mu',
 'ν':r'\nu','ξ':r'\xi','π':r'\pi','σ':r'\sigma','χ':r'\chi','ψ':r'\psi',
 '²':'^2','₂':'_2','ℓ':r'\ell','→':r'\to','↦':r'\mapsto','⇒':r'\Rightarrow',
 '∂':r'\partial','∇':r'\nabla','∈':r'\in','−':'-','√':r'\sqrt',
 '∫':r'\int','≠':r'\ne','≤':r'\le','≥':r'\ge','⊂':r'\subset',
 '⊃':r'\supset','⊆':r'\subseteq','⊊':r'\subsetneq','⊕':r'\oplus',
 '⊗':r'\otimes','⌊':r'\lfloor','⌋':r'\rfloor','⟩':r'\rangle',
 '†':r'\dagger','′':"'",'×':r'\times','·':r'\cdot'}


def mathtext(s):
    # Brace parenthesized powers/subscripts before replacing Unicode signs.
    s=re.sub(r'([_^])\(([^()]*)\)',r'\1{\2}',s)
    s=re.sub(r'_([A-Za-z]{2,})',r'_{\1}',s)
    s=s.replace('√det',r'\sqrt{\det G}')
    s=re.sub(r'√\(([^()]*)\)',r'\\sqrt{\1}',s)
    s=s.replace('R_≥0',r'\mathbb R_{\ge0}')
    for char, command in mathmap.items():
        s=s.replace(char,command+' ' if command.startswith('\\') else command)
    s=s.replace('dim',r'\dim ').replace('trγ',r'\operatorname{tr}\gamma')
    s=s.replace('Ū',r'\overline U')
    return s


def textpart(s):
    s=re.sub(r'\[([^]]+)\]\([^)]*\)',r'\1',s)
    # Preserve simple bold emphasis after escaping, including classification labels.
    s=s.replace('**','@@BOLD@@')
    holds=[]
    def hold(value):
        key=f'ZZQHOLD{len(holds)}QZZ'
        holds.append(value)
        return key
    # Convert each explicitly mathematical token into editable inline TeX.
    pattern=re.compile(r'[^\s]+')
    chars=set(mathmap)|{'_','^','̄'}
    def token(m):
        val=m.group()
        if not any(c in chars for c in val):
            return val
        prefix='';suffix=''
        while val and val[-1] in '.,;:':
            suffix=val[-1]+suffix;val=val[:-1]
        return hold(r'\('+mathtext(val)+r'\)')+suffix
    s=pattern.sub(token,s)
    s=s.replace('\\',r'\textbackslash{}').replace('&',r'\&').replace('%',r'\%').replace('#',r'\#')
    s=s.replace('_',r'\_').replace('{',r'\{').replace('}',r'\}')
    s=s.replace('§',r'\S{}').replace('–','--').replace('…',r'\ldots{}').replace('∎',r'\(\square\)')
    s=s.replace('ä',r'\"a').replace('ü',r'\"u').replace('\xa0',' ')
    parts=s.split('@@BOLD@@')
    s=''.join(p if i%2==0 else r'\textbf{'+p+'}' for i,p in enumerate(parts))
    for i,value in enumerate(holds):
        s=s.replace(f'ZZQHOLD{i}QZZ',value)
    return s


body=proof[proof.index('## 1. '):]
pieces=re.split(r'(\\\[.*?\\\])',body,flags=re.S)
rendered=[]
for piece in pieces:
    if piece.startswith(r'\['):
        rendered.append(piece)
        continue
    for para in piece.split('\n\n'):
        para=para.strip()
        if not para:
            continue
        if para.startswith('## '):
            title=re.sub(r'^## \d+\.\s*','',para)
            rendered.append(r'\section{'+textpart(title)+'}')
        else:
            rendered.append(textpart(para)+'\n')
core='\n\n'.join(rendered)
# Put explicit literature citations at the proof's actual dependency points.
core=core.replace('Wigderson--Zuiddam Theorem 4.16',r'Wigderson--Zuiddam Theorem 4.16~\cite{WigdersonZuiddam2025}')
core=core.replace('EG Theorem 1.1 supplies',r'EG Theorem 1.1~\cite{EG2026} supplies')
core=core.replace('Vrana--Zuiddam Theorem 1.9',r'Vrana--Zuiddam Theorem 1.9~\cite{VranaZuiddam2026}')
core=core.replace('classical intrinsic-volume normal-cone formulas;',r'classical intrinsic-volume normal-cone formulas~\cite{Tropp2018Convex};')
core=core.replace("Cheeger--Müller--Schrader's theorem",r"Cheeger--M\"uller--Schrader's theorem~\cite{CheegerMullerSchrader1984}")
closing=r'''
\section{Finite checks and reproducibility}

\status{N,D} A separate implementation, \texttt{reproduce\_spectral\_geometry.py}, records 48 distinct named checks. It does not import or execute a prior experiment. Euclidean simplex dihedrals are obtained by projecting the two opposite vertex vectors away from a hinge span; Gram determinants independently provide hinge contents. The program assembles the alternating intrinsic volumes and the incidence-weighted hinge sums separately. The cases include single simplices, closed simplex boundaries, unit cubes with Kuhn triangulations and disconnected-link countercontrols in dimensions two, three and four. It checks the appropriate homogeneity and the missing boundary coefficient. These evaluations provide finite implementation evidence for the proved identity, not a substitute for the proof.

\status{N,D,O} Exact rational arithmetic separately verifies the regional scale relation, nested normalization, nontrivial scale holonomy, the connected four-point contradiction and its absolute-error margin $59/50$ at error $1/10$. For a unit three-ball, radial conformal variations $\gamma=2r^k\delta$ with $k=0,2,4,6$ give
\[
\frac{\delta A-2\delta V}{4\pi}=2-\frac{6}{k+3},\qquad
\delta R=-4k(k+1)r^{k-2}\quad(k>0).
\]
Integrating the quadratic weight gives precisely the same rational value on the curvature side. A constant weight chosen to fit the $k=2$ case fails for $k=4$. This checks the normalization and illustrates why a constant-curvature shortcut cannot replace the weighted identity on a nonconstant perturbation. The exact finite calculation says nothing about convergence of a sequence of microscopic models.

\status{D,L,C} The complete logical stopping point is therefore explicit. A genuine algebraic point may support local geometric data; compatible physical calibrations can glue an atlas; classical intrinsic-volume geometry identifies its curvature; and a controlled common continuum variation permits the weighted response. Each step preserves information about its domain. The substantial imported theorems are credited, the operational scopes are stated, and failed identifications remain counterexamples. Physical selection and a common curved relativistic realization are unresolved hypotheses, not conclusions inferred from agreement of a few coefficients.

\bibliographystyle{plain}
\bibliography{../references/references}
\end{document}
'''
output=intro+core+closing
# Editorial pass on inline formulae spanning prose-token boundaries. These are
# ordinary editable LaTeX replacements, not a change of scientific definitions.
replacements={
 r'p(S)=V1(conv \(x_S)/V1(conv\) \(x_V)\)':r'\(p(S)=V_1(\operatorname{conv}x_S)/V_1(\operatorname{conv}x_V)\)',
 r'\(2^\lfloor n\) \(log_2q\rfloor \) and \(2^(\lfloor n\) \(log_2q\rfloor +1)\)':r'\(2^{\lfloor n\log_2q\rfloor}\) and \(2^{\lfloor n\log_2q\rfloor+1}\)',
 r'\(H(D_S(q))=V1(conv\) \(S)log_2q\)':r'\(H(D_S(q))=V_1(\operatorname{conv}S)\log_2q\)',
 r'\(\sqrt{\det G}\) G/m!':r'\(\sqrt{\det G}/m!\)',
 r'\(H=\otimes _{eD}_{S_e}(q_e)\)':r'\(H=\bigotimes_e D_{S_e}(q_e)\)',
 r'\((A\oplus _{UB})^\otimes n\)':r'\((A\oplus_U B)^{\otimes n}\)',
 r'\(D_U(binomial(n,j))\otimes A^\otimes j\otimes B^\otimes (n-j)\)':r'\(D_U(\binom nj)\otimes A^{\otimes j}\otimes B^{\otimes(n-j)}\)',
 r'\(binomial(n,j)^e\)':r'\(\binom nj^e\)',
 r'G(A\oplus _{UB})':r'G(A\oplus_U B)',
 r'\(1\le T\le D_U(rank\) T)':r'\(1\le T\le D_U(\operatorname{rank}T)\)',
 r'\(c_U=c_{Ve}_{UV}\)':r'\(c_U=c_Ve_{UV}\)',
 r'\(\theta _i=r_i/\sum _{jr}_j\)':r'\(\theta_i=r_i/\sum_jr_j\)',
 r'\(A=\xi ^2\sqrt (s\) \(r_1r_2r_3)\)':r'\(A=\xi^2\sqrt{s r_1r_2r_3}\)',
 r'\(e_{edge},face=2/3\)':r'\(e_{\mathrm{edge,face}}=2/3\)',
 r'\(J\psi =\psi \otimes |ready\rangle \)':r'\(J\psi=\psi\otimes|\mathrm{ready}\rangle\)',
 r'J\dagger ':r'J^\dagger ',
 r'\(x_k=(k\xi ,(k\) mod \(2)\sqrt 3\xi )\)':r'\(x_k=(k\xi,(k\bmod2)\sqrt3\xi)\)',
 r'\({v:dist(s,v)\le k}\)':r'\(\{v:\operatorname{dist}(s,v)\le k\}\)',
 r'\theta _h\sigma ':r'\theta_{h\sigma}',
 r'\sum _{hv}_h':r'\sum_hv_h',
 r'\(V_{d-2}=one\) half':r'\(V_{d-2}\) equal to one half',
 r'^int':r'^{\mathrm{int}}',
 r'\(\sum _\sigma (-1)^{\dim \sigma -1}\mu {cuts\) splitting \(\sigma }=\int \chi (K_C)d\mu \)':r'\(\sum_\sigma(-1)^{\dim\sigma-1}\mu\{C:C\text{ splits }\sigma\}=\int\chi(K_C)\,d\mu(C)\)',
 r'\(w_\ell (x)=\ell ^-1\int _0^\ell \) \(s1_(r(x)<s)ds\)':r'\(w_\ell(x)=\ell^{-1}\int_0^\ell s\mathbf1_{\{r(x)<s\}}\,ds\)',
 r'\(2\delta V=\int _{Utr}\gamma \)':r'\(2\delta V=\int_U\operatorname{tr}\gamma\,dV\)',
 r'\(2\delta A=\int _\partial U(tr\gamma -\gamma _\nu \nu )\)':r'\(2\delta A=\int_{\partial U}(\operatorname{tr}\gamma-\gamma_{\nu\nu})\,dA\)',
 r'\(\int _\partial U(H-\kappa )f\)':r'\(\int_{\partial U}(H-\kappa)f\,dA\)',
 r'\(\kappa =(n-1)Area(\partial U)/(nVol\) U)>0':r'\(\kappa=(n-1)\operatorname{Area}(\partial U)/(n\operatorname{Vol}U)>0\)',
 r'\(\delta S_{spec}[w_B]=(4\pi )^-1\int w_B\) \(\delta R\)':r'\(\delta\mathcal S_{\rm spec}[w_B]=(4\pi)^{-1}\int w_B\delta R\,dV\)',
 r'Cheeger--M\"uller--Schrader\'s theorem':r'Cheeger--M\"uller--Schrader\'s theorem~\cite{CheegerMullerSchrader1984}',
}
for old,new in replacements.items():
    output=output.replace(old,new)
output=output.replace('…',r'\ldots ')
output=re.sub(r'\^-(\d+)',r'^{-\1}',output)
output=output.replace('log_2',r'\log_2').replace(r'\\log_2',r'\log_2')
output=output.replace(r'\((d-1)-simplex\)',r'\((d-1)\)-simplex')
output=output.replace(r'\((d-1)-faces\)',r'\((d-1)\)-faces')
output=output.replace(r'\((d-2)-volume\)',r'\((d-2)\)-volume')
output=output.replace(r'\((k-1)-cell\)',r'\((k-1)\)-cell')
output=output.replace(r'\binom nj^e',r'{\binom nj}^{e}')
output=output.replace(r'\(-p\) log \(p-(1-p)log(1-p)\)',r'\(-p\log p-(1-p)\log(1-p)\)')
output=output.replace(r'\(A=exp\sum \mu _b\) log \(a_b\), \(B=exp\sum \mu _b\) log \(b_b\)',r'\(A=\exp(\sum_b\mu_b\log a_b)\), \(B=\exp(\sum_b\mu_b\log b_b)\)')
output=output.replace(r'\(S_{spec}^{\mathrm{int}}=(2\pi )^{-1}\sum _{int}\) \(v_h\) \(\epsilon _h\)',r'\(\mathcal S_{\rm spec}^{\rm int}=(2\pi)^{-1}\sum_{h\,\rm int}v_h\epsilon_h\)')
output=output.replace(r'\(Q_{curv}=\sum _{int}\) \(\epsilon _h\) \(H^{d-2}|_h\)',r'\(Q_{\rm curv}=\sum_{h\,\rm int}\epsilon_h\mathcal H^{d-2}|_h\)')
output=output.replace(r'\(d(2\pi Vcal)=\sum _{int}\) \(\epsilon _h\) \(dv_h+\sum _{boundary}\) \(\psi _h\) \(dv_h\)',r'\(d(2\pi\mathcal V_{d-2})=\sum_{h\,\rm int}\epsilon_h\,dv_h+\sum_{h\subset\partial K}\psi_h\,dv_h\)')
output=output.replace(r'\(\xi ^2[[4,2],[2,4]]\)',r'\(\xi^2\left(\begin{smallmatrix}4&2\\2&4\end{smallmatrix}\right)\)')
output=output.replace(r'Cheeger--M\"uller--Schrader\'s theorem concerns',r'Cheeger--M\"uller--Schrader\'s theorem~\cite{CheegerMullerSchrader1984} concerns')
# Use a single math span for several important calibrated expressions.
output=output.replace(r'\(H_V(T)=c_V\) \(\log_2F_V(T)\)',r'\(H_V(T)=c_V\log_2F_V(T)\)')
output=output.replace(r'\(l_{ij}=c\) \(\log_2F(D_{ij}(2))\)',r'\(l_{ij}=c\log_2F(D_{ij}(2))\)')
output=output.replace(r'\(c_U\) \(\log_2F_U(T)=c_V\) \(\log_2F_V(\iota T)\)',r'\(c_U\log_2F_U(T)=c_V\log_2F_V(\iota T)\)')
output=output.replace(r'\(c=\xi \sum _i\) \(r_i\)',r'\(c=\xi\sum_i r_i\)')
output=output.replace(r'\(\xi \sum _i\) \(r_i\)',r'\(\xi\sum_i r_i\)')
# Split long equations for ordinary article margins.
output=output.replace(r'''DR_h(\gamma)=\nabla^i\nabla^j\gamma_{ij}-\Delta\operatorname{tr}\gamma-\operatorname{Ric}:\gamma,
\qquad DR_h^*w=\nabla^2w-h\Delta w-w\operatorname{Ric}.''',r'''\begin{aligned}
DR_h(\gamma)&=\nabla^i\nabla^j\gamma_{ij}-\Delta\operatorname{tr}\gamma-\operatorname{Ric}:\gamma,\\
DR_h^*w&=\nabla^2w-h\Delta w-w\operatorname{Ric}.
\end{aligned}''')
output=output.replace(r'''\int_UwDR_h(\gamma)=\int_U\gamma:DR_h^*w+
\int_{\partial U}\{w[(\operatorname{div}\gamma)(\nu)-\partial_\nu\operatorname{tr}\gamma]
-\gamma(\nu,\nabla w)+(\partial_\nu w)\operatorname{tr}\gamma\}.''',r'''\begin{aligned}
\int_UwDR_h(\gamma)={}&\int_U\gamma:DR_h^*w\\
&+\int_{\partial U}\bigl\{w[(\operatorname{div}\gamma)(\nu)-\partial_\nu\operatorname{tr}\gamma]\\
&\hspace{24mm}-\gamma(\nu,\nabla w)+(\partial_\nu w)\operatorname{tr}\gamma\bigr\}.
\end{aligned}''')
output=output.replace(r'''\delta A-\kappa\delta V+\tfrac12\int_UwDR_h(\gamma)
=\tfrac12\int_U\gamma:(DR_h^*w-\kappa h)
+\tfrac12\int_{\partial U}(\partial_\nu w+1)(\operatorname{tr}\gamma-\gamma_{\nu\nu}).''',r'''\begin{aligned}
\delta A-\kappa\delta V+\tfrac12\int_UwDR_h(\gamma)
={}&\tfrac12\int_U\gamma:(DR_h^*w-\kappa h)\\
&+\tfrac12\int_{\partial U}(\partial_\nu w+1)(\operatorname{tr}\gamma-\gamma_{\nu\nu}).
\end{aligned}''')
# The shared gravity bibliography key is supplied by the root workstream.
out=ROOT/'manuscripts'/'spectral_geometry.tex'
out.parent.mkdir(exist_ok=True)
out.write_text(output,encoding='utf-8')
print('Wrote',out,'words',len(output.split()),'CR',output.encode().count(bytes([13])))
