"""Compatible exchange subspaces, nonuniform vacuum weights and a recovery control."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.special import entr


HERE = Path(__file__).resolve().parent
EYE = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
SPIN = [X/2,Y/2,Z/2]
TILE_AREA = np.sqrt(3.)


def entropy(state):
    eig = np.linalg.eigvalsh(state)
    assert eig.min()>-2e-12
    return float(entr(np.maximum(eig,0.)).sum())


def logarithm(state):
    vals, vecs = eigh(state)
    assert vals[0]>0
    return (vecs*np.log(vals))@vecs.conj().T


def relative(r,s):
    return float(np.trace(r@(logarithm(r)-logarithm(s))).real)


def power(s, exponent):
    vals, vecs=eigh(s)
    return (vecs*vals**exponent)@vecs.conj().T


def embedding():
    # Encoded order is location, carrier spin, anchor spin.
    # Physical order is matter (empty/up/down), anchor, outer (empty/up/down).
    v=np.zeros((3,2,3,2,2,2))
    for loc,c,a in np.ndindex(2,2,2):
        v[c+1 if loc==0 else 0,a,0 if loc==0 else c+1,loc,c,a]=1.
    return v.reshape(18,8)


def reduce(state):
    dense=state.reshape(3,2,3,3,2,3)
    return dict(M=np.einsum("maknak->mn",dense),Y=np.einsum("makmal->kl",dense),
                X=np.trace(dense,axis1=2,axis2=5).reshape(6,6))


def characterize(field=.6):
    # Ferromagnetic hopping is spin independent. Exchange with the anchor is AF.
    hop=.8
    spin_h = sum(np.kron(s,s) for s in SPIN)+field*(np.kron(SPIN[2],EYE)-np.kron(EYE,SPIN[2]))
    h0=np.kron(-hop*X,np.eye(4))+np.kron(EYE,spin_h)
    emb=embedding()
    en,u=eigh(h0)
    assert en[1]-en[0]>0
    psi=emb@u[:,0]
    marg=reduce(np.outer(psi,psi.conj()))
    k=-logarithm(marg["M"])

    # The orbital projector and the low-spin energy projector are independent
    # compatibility tests. The latter comes from a separate clamped spin dimer.
    e_f,spinvec=eigh(spin_h)
    sf=np.outer(spinvec[:,0],spinvec[:,0].conj())
    orbital=(EYE+X)/2
    wt=reduce(emb@np.kron(orbital,sf)@emb.conj().T)["M"]
    np.testing.assert_allclose(wt/np.trace(wt),marg["M"],atol=1e-12)
    tau=np.trace(sf.reshape(2,2,2,2),axis1=1,axis2=3)
    # Independent calibration: pin to the assembled branch and inspect the
    # outer marginal's spectrum. Equivalently remove hopping and pin outside.
    clamp=np.diag([0.,1.])
    cal=reduce(emb@np.kron(clamp,sf)@emb.conj().T)
    eta=entropy(cal["Y"])/TILE_AREA
    carrier_up=(EYE+Z)/2
    fields={"location":np.kron(Z,np.eye(4)),
            "polarized_location":np.kron(Z,np.kron(carrier_up,EYE)),
            "spin_field":np.kron(EYE,np.kron(SPIN[2],EYE)-np.kron(EYE,SPIN[2])),
            "transverse_location":np.kron(Z,np.kron(X,EYE))}
    responses={}
    for name,source in fields.items():
        # Ground states of H-s*source varied about s=0.
        dvec=u[:,1:]@((u[:,1:].conj().T@(source@u[:,0]))/(en[1:]-en[0]))
        dpsi=emb@dvec
        dm=reduce(np.outer(dpsi,psi.conj())+np.outer(psi,dpsi.conj()))
        ds=float(np.trace(k@dm["M"]).real)
        de=float(-np.trace(logarithm(marg["Y"])@dm["Y"]).real)
        dt=float(-dm["M"][0,0].real)
        slope_geom=-eta*TILE_AREA*dt
        form=float(np.trace((-logarithm(tau)-entropy(tau)*EYE)@dm["M"][1:,1:]).real)
        np.testing.assert_allclose(form,ds+slope_geom,atol=1e-12)
        def all_entropies(s):
            _,w=eigh(h0-s*source)
            p=emb@w[:,0]
            mr=reduce(np.outer(p,p.conj()))
            sm=entropy(mr["M"])
            se=(entropy(mr["X"])+entropy(mr["Y"]))/2
            sc=entropy(mr["X"])-sm
            area=TILE_AREA*float(mr["M"][0,0].real)
            return np.array([sm,se,sc,area])
        diffs=[]
        for eps in (1e-4,2.5e-5):
            diffs.append(((all_entropies(eps)-all_entropies(-eps))/(2*eps)).tolist())
        np.testing.assert_allclose(diffs[-1],[ds,de,de-ds,-TILE_AREA*dt],atol=2e-8)
        responses[name]=dict(matter=ds, excess=de, conditional_C_given_M=de-ds,
                             area_rate=-TILE_AREA*dt, eta_area=slope_geom,
                             matter_plus_area=ds+slope_geom, matter_plus_excess=ds+de,
                             commutator_with_marginal_rate=float(np.linalg.norm(wt@dm["M"]-dm["M"]@wt)),
                             centered_entropy_and_area=diffs)
    # Spin-preserving charge measurements include X on the occupied multiplet.
    sx=np.zeros((3,3))
    sx[1:,1:]=X
    delta_information=[]
    area_ref=TILE_AREA*.5
    for strength in (-.7,.11,.53):
        _,vectors=eigh(h0-strength*fields["location"])
        state=emb@vectors[:,0]
        joint=np.outer(state,state.conj())
        local=reduce(joint)
        t=float(1-local["M"][0,0].real)
        area=TILE_AREA*(1-t)
        area_loss=entropy(local["M"])-entropy(marg["M"])+eta*(area-area_ref)
        complete_loss=entropy(local["M"])+entropy(local["Y"])-entropy(marg["M"])-entropy(marg["Y"])
        divergence=t*np.log(2*t)+(1-t)*np.log(2*(1-t))
        np.testing.assert_allclose([area_loss,complete_loss],[-divergence,-2*divergence],atol=2e-13)
        diagonal=np.diag(np.diag(joint))
        dep=reduce(diagonal)
        dephased_excess=(entropy(dep["X"])+entropy(dep["Y"])-entropy(diagonal))/2
        np.testing.assert_allclose(dephased_excess,entropy(local["Y"])/2,atol=2e-13)
        delta_information.append(dict(strength=strength,matter_probability=t,area_loss=area_loss,
                                      complete_loss=complete_loss,bernoulli_cost=divergence,
                                      dephased_excess=dephased_excess))
    return dict(field=field,hop=hop,full_gap=float(en[1]-en[0]),spin_gap=float(e_f[1]-e_f[0]),
                spin_probabilities=np.diag(tau).real.tolist(),eta=eta,
                spin_modular_commutator=float(np.linalg.norm(k@sx-sx@k)),
                dephased_eta=eta/2,
                dephased_location_defect=responses["location"]["matter"]+responses["location"]["eta_area"]/2,
                responses=responses,finite_scalar=delta_information)


def quantum_compression(gamma=.4, tilt=.6):
    # A partial excitation swap with an initialized qubit defines the
    # physically compatible two-dimensional image before regional readout.
    v=np.array([[1.,0.],[0.,np.sqrt(gamma)],[0.,np.sqrt(1-gamma)],[0.,0.]])
    def channel(r):
        return np.trace((v@r@v.T).reshape(2,2,2,2),axis1=1,axis2=3)
    sigma=EYE/2
    logical=(EYE+tilt*X)/2
    sb=channel(sigma)
    rb=channel(logical)
    normalized=power(sb,-.5)@rb@power(sb,-.5)
    recovered=power(sigma,.5)@v.T@np.kron(normalized,EYE)@v@power(sigma,.5)
    global_cost=relative(logical,sigma)
    local_cost=relative(rb,sb)
    assert global_cost>local_cost>0
    max_conditional_entropy=entropy(logical)-entropy(rb)
    log_weight=float(np.trace(rb@logarithm(2*sb)).real)
    np.testing.assert_allclose(max_conditional_entropy,log_weight-(global_cost-local_cost),atol=1e-14)
    return dict(swap_probability=gamma,tilt=tilt,W_spectrum=np.linalg.eigvalsh(2*sb).tolist(),
                noncommuting_state_norm=float(np.linalg.norm(rb@sb-sb@rb)),
                full_relative_entropy=global_cost, regional_relative_entropy=local_cost,
                strict_cost_gap=global_cost-local_cost,
                maximum_conditional_entropy=max_conditional_entropy,log_weight_expectation=log_weight,
                recovery_defect=float(np.linalg.norm(channel(recovered)-rb)))


def run():
    return dict(exchange=[characterize(h) for h in (0.,.3,.6,1.2)],compression=quantum_compression())


if __name__=="__main__":
    result=run()
    (HERE/"results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(result["exchange"][2])
    print(result["compression"])
