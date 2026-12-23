"""Test local recovery on the existing four-station BCC vacuum and reanalyse its entropy archive."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh, expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
FRAMES = HERE.parent/"../gravitation/boundary-charges"/"frames"
sys.path.insert(0, str(FRAMES))
from station import Region, bundles, frame_space


def entropy(rho):
    w = np.maximum(np.linalg.eigvalsh(rho), 0.)
    return float(-xlogy(w,w).sum())


def power(rho, exp):
    w, u = eigh(rho)
    assert min(w) > 1e-12
    return (u * w**exp) @ u.conj().T


def distance(x, y):
    return float(np.abs(np.linalg.eigvalsh(x-y)).sum()/2)


def marginal(rho, dims, keep):
    rest = [i for i in range(len(dims)) if i not in keep]
    order = list(keep)+rest
    size = int(np.prod([dims[i] for i in keep]))
    arr = rho.reshape((*dims,*dims)).transpose(order+[a+len(dims) for a in order])
    return np.trace(arr.reshape(size,-1,size,rho.shape[0]//size),axis1=1,axis2=3)


def joint_density(model, psi, d):
    # Geometry coordinates in the archive use row-major ordering. Matter uses
    # little-endian occupation digits (site 0 is the low digit).
    amp = model.expand(psi).reshape(d,d,4,4,-1).transpose(0,3,1,2,4).reshape((d*4)**2,-1)
    return amp @ amp.conj().T


def analyse(rho, d, recovery=False, matter_dim=4):
    dims = (d,matter_dim,d,matter_dim)
    p1,p2,r1,r2,r = [marginal(rho,dims,axes) for axes in ((0,1),(2,3),(1,),(3,),(1,3))]
    ip = entropy(p1)+entropy(p2)-entropy(rho)
    im = entropy(r1)+entropy(r2)-entropy(r)
    result = dict(full_mutual_information=ip, matter_mutual_information=im, loss=ip-im)
    if recovery:
        local = np.kron(power(r1,-.5), power(r2,-.5))
        normalized = local @ r @ local
        # Lift the normalized matter matrix in the physical order R1,M1,R2,M2.
        inside = np.kron(np.eye(d*d),normalized).reshape(d,d,matter_dim,matter_dim,d,d,matter_dim,matter_dim)
        inside = inside.transpose(0,2,1,3,4,6,5,7).reshape(rho.shape)
        root = np.kron(power(p1,.5),power(p2,.5))
        recovered = root @ inside @ root
        assert abs(np.trace(recovered)-1)<1e-10
        assert max(distance(marginal(recovered,dims,(0,1)),p1),
                   distance(marginal(recovered,dims,(2,3)),p2))<1e-10
        result.update(recovered_state_trace_distance=distance(recovered,rho),
                      recovered_matter_trace_distance=distance(marginal(recovered,dims,(1,3)),r))
    return result


def previous_vacuum(d=3, coupling=.25):
    phases, kinetic, cos = frame_space(d)
    bond = [sparse.kron(sparse.diags(1+coupling*cos[:,i]),h,format="csr")
            for i,h in enumerate(bundles())]
    kin = [sparse.kron(t,sparse.eye(70),format="csr") for t in kinetic]
    h = sum(kin)+sum(bond)
    hf = kin[0]+(bond[0]+bond[-1])/2
    en,u = eigsh(h,k=1,which="SA",v0=np.random.default_rng(2026).normal(size=h.shape[0]),tol=1e-13)
    psi = u[:,0]
    model = Region(phases,d,[0,1])
    pulse = h@hf-hf@h
    ref = analyse(joint_density(model,psi,d),d,True)
    slopes = []
    for step in (2e-4,1e-4):
        plus,minus = [analyse(joint_density(model,expm_multiply(k*pulse,psi),d),d)
                      for k in (step,-step)]
        slopes.append((plus["loss"]-minus["loss"])/(2*step))
    assert abs(slopes[0]-slopes[1]) < 2e-7
    return dict(ground_energy=en[0],residual=np.linalg.norm(h@psi-en[0]*psi),
                reference=ref,station0_pulse_loss_derivatives=slopes)


def archive():
    rows = []
    for d,g in ((3,"0"),(3,"0.25"),(5,"0.25"),(7,"0.25"),(9,"0.25")):
        data = json.loads((FRAMES/f"station_d{d}_g{g}.json").read_text())
        one = np.array(data["regions"]["0"]["entropies_full_matter_frames"])
        pair = np.array(data["regions"]["01"]["entropies_full_matter_frames"])
        ip,im,ir = 2*one-pair
        # The half-flux ring is symmetric under reflection about the 0--1
        # seam (including the transformed spinor and twist gauge).
        pulse = data["probes"]
        loss_slope = (pulse["lapse0"]["modular"]["0"]["conditional"]
                      +pulse["lapse1"]["modular"]["0"]["conditional"]
                      -pulse["lapse0"]["modular"]["01"]["conditional"])
        rows.append(dict(angles=d,coupling=float(g),full_MI=ip,matter_MI=im,frame_MI=ir,
                         loss=ip-im,station0_pulse_loss_derivative=loss_slope))
    return rows


def matrix_controls():
    # A correlated matter state with independent frame ancillas saturates the
    # bound. A coherent frame pair adds a known positive information loss.
    matter = np.array([[.4,0,0,.14j],[0,.08,0,0],[0,0,.12,0],[-.14j,0,0,.4]])
    anc1 = np.diag([.35,.65])
    anc2 = np.array([[.6,.11],[.11,.4]])
    bell = np.array([1,0,0,1])/np.sqrt(2)
    pair = .66*np.outer(bell,bell)+.34*np.eye(4)/4
    out = []
    for frames in (np.kron(anc1,anc2),pair):
        density = np.kron(frames,matter).reshape((2,)*8).transpose(0,2,1,3,4,6,5,7).reshape(16,16)
        row = analyse(density,2,True,matter_dim=2)
        expected = entropy(marginal(frames,(2,2),(0,)))+entropy(marginal(frames,(2,2),(1,)))-entropy(frames)
        assert abs(row["loss"]-expected)<1e-12
        out.append(row)
    assert out[0]["recovered_state_trace_distance"]<1e-12
    return out


def original_receiver():
    split = json.loads((FRAMES.parent/"modular/charges.json").read_text())
    original = json.loads((HERE.parent/"statistical-foundation/cyclic/joint.json").read_text())
    rows = next(r for r in split if r["gamma"]==.008 and r["representation"]=="independent")["sources"]
    native = next(r for r in original if r["gamma"]==.008 and r["t"]==.3)
    predicted = next(r for r in native["rows"] if r["source"]=="native_assisted_edge")
    out = {}
    for name, row in rows.items():
        full = -row["full"]
        conditional = row["endpoints"]+row["correlation"]
        assert abs(full+conditional+row["matter"])<1e-13
        out[name] = dict(full_receiver=full,returning_endpoints=conditional,matter_receiver=-row["matter"])
    assisted = out["assisted_edge_0"]
    assert abs(assisted["full_receiver"]-predicted["complete_conditional_slope"])<2e-9
    assisted["flat_prediction_for_full_receiver"] = predicted["flat_predicted_completion"]
    return out


def main():
    records = archive()
    ed = previous_vacuum()
    assert abs(ed["reference"]["loss"]-records[1]["loss"]) < 1e-10
    assert abs(ed["station0_pulse_loss_derivatives"][-1]-records[1]["station0_pulse_loss_derivative"])<1e-7
    out = dict(archive=records,independent_three_angle_state=ed,algebra_controls=matrix_controls(),
               original_receiver=original_receiver())
    print(json.dumps(out, indent=2))
    (HERE/"sewing_check.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(1):
        main()

