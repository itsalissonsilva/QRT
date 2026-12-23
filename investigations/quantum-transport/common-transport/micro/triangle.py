"""Native hopping and spin exchange on responsive triangular matter apertures."""
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
EDGES = ((0, 1), (1, 2), (2, 0))
JF, JR, MOVE = -0.6, 1.0, 0.35


def exchange(n, i, j):
    """Permutation of the two spins, using tensor order site 0 first."""
    basis = np.arange(2**n)
    a, b = n-1-i, n-1-j
    xor = ((basis >> a) ^ (basis >> b)) & 1
    target = basis ^ (xor << a) ^ (xor << b)
    return np.eye(2**n)[target]


def native_port():
    """Coherent ordinary fermion hop; rows are final double-occupation channels."""
    masks = [sum(1 << k for k in occ) for occ in combinations(range(4), 2)]
    hop = np.zeros((len(masks), len(masks)))
    for j, state in enumerate(masks):
        for spin in (0, 1):
            i, f = spin, spin+2
            if not state & (1 << i) or state & (1 << f):
                continue
            rest = state ^ (1 << i)
            parity = ((state & ((1 << i)-1)).bit_count() + (rest & ((1 << f)-1)).bit_count())
            hop[masks.index(rest | (1 << f)), j] += (-1)**parity
    singles = [masks.index((1 << a) | (1 << (b+2))) for a,b in product(range(2),repeat=2)]
    contrast = hop[:,singles].T @ hop[:,singles]
    return float(np.max(abs(contrast-(np.eye(4)-exchange(2,0,1)))))


def cell():
    ident = np.eye(64)
    def spin_dot(i,j):
        return exchange(6,i,j)/2 - ident/4
    h = sum(JF*spin_dot(i+l,j+l) for i,j in EDGES for l in (0,3))
    h += sum(JR*spin_dot(i,i+3) for i in range(3))
    all_energy = np.linalg.eigvalsh(h)
    s2 = 6*.75*ident + 2*sum(spin_dot(i,j) for i,j in combinations(range(6),2))
    mag, states = eigh(s2)
    singlet = states[:,abs(mag)<1.e-11]
    energies, v = eigh(singlet.T @ h @ singlet)
    vec = singlet @ v
    assert len(energies)==5 and abs(energies[0]-all_energy[0])<1.e-11
    ports = np.array([(ident-exchange(6,i,j))/2 for i,j in EDGES])
    return energies-energies[0], vec, ports, all_energy[1]-all_energy[0]


def entropy(m):
    p = np.clip(np.linalg.eigvalsh(m),0,1)
    return -float(np.sum(xlogy(p,p)))


def rho_face(state):
    mat = state.reshape(8,8)
    return mat @ mat.conj().T


def prices(state):
    """Compute the measured doublon amplitude by contracting the actual spin wave."""
    tensor = state.reshape((2,)*6)
    outcomes = []
    for i,j in EDGES:
        pair = np.moveaxis(tensor,(i,j),(0,1))
        # The single doubly occupied outgoing state has amplitude up-down minus down-up.
        outcomes.append(np.linalg.norm(pair[0,1]-pair[1,0])**2)
    return np.array(outcomes)


def area(squared_rates):
    ab, bc, ca = 1/np.asarray(squared_rates)
    gram = np.array([[ab, (ab+ca-bc)/2],[(ab+ca-bc)/2, ca]])
    return np.sqrt(np.linalg.det(gram))/2


def calibration(v,ports):
    ground = v[:,0]
    rates = prices(ground)
    a0 = area(rates)
    # This is an equilibrium spin-sector probability. Read its modular odds before the bias.
    plow = 2*sum(ports)/3
    w = float(ground @ plow @ ground)
    eta = w*np.log((1-w)/w)/a0
    assert 0<w<.5 and np.ptp(rates)<1.e-11
    return dict(w=w,mean_singlet=rates.mean()/2,squared_rate=rates.mean(),area0=a0,
                eta=eta,rho_face_eigenvalues=np.linalg.eigvalsh(rho_face(ground)).tolist())


def grid_profiles(delta,v,ports,cal):
    side = 3
    points = list(product(range(side),repeat=3))
    adjacency = np.zeros((len(points),len(points)))
    for i,x in enumerate(points):
        for axis in range(3):
            for sign in (-1,1):
                y = list(x)
                y[axis] = (y[axis]+sign)%side
                adjacency[i,points.index(tuple(y))]=1
    eig, fourier = eigh(np.diag(adjacency.sum(axis=1))-adjacency)
    gaps = delta[None,1:] + MOVE*eig[:,None]
    sources = [
        ("one_exchange",[((0,0,0),[1.,0.,0.])]),
        ("signed_pair",[((0,0,1),[-.4,.25,.9]),((1,0,2),[0.,-1.,.12])]),
    ]
    ground = v[:,0]
    e, unitary = eigh(rho_face(ground))
    kmod = (unitary*(-np.log(e))) @ unitary.T
    rows = []
    for tag, terms in sources:
        b = np.zeros((len(points),4))
        for x,weights in terms:
            drive = np.tensordot(weights,ports,axes=1)
            b[points.index(x)] += v[:,1:].T @ drive @ ground
        xi = (fourier.T @ b)/gaps
        for t in (0.,.31,.83,1.45,2.2):
            propagated = np.exp(-1j*t*gaps)*xi
            for order in (0,1,2):
                matter = fourier @ ((-1j*gaps)**order*propagated) @ v[:,1:].T
                for p in ((0,0,0),(0,0,1),(1,0,1),(1,1,2)):
                    tangent = matter[points.index(p)].reshape(8,8)
                    drho = tangent @ ground.reshape(8,8).T
                    dc = -2*np.trace(kmod @ drho).real
                    h = 2e-5
                    a = []
                    for step in (-h,h):
                        evolved = ground+step*tangent.ravel()
                        evolved /= np.linalg.norm(evolved)
                        a.append(area(prices(evolved)))
                    da = (a[1]-a[0])/(2*h)
                    rows.append(dict(source=tag,time=t,derivative_order=order,position=p,
                                     completion=dc,delta_area=da,eta_delta_area=cal["eta"]*da))
    assert max(abs(r["completion"]-r["eta_delta_area"]) for r in rows)<5.e-8
    return rows


def two_cells(delta,v,ports,cal):
    """Direct matter-biased ground states with an entangling source; no linear-response input."""
    n=len(delta)
    swap = np.eye(n*n).reshape(n,n,n,n).swapaxes(0,1).reshape(n*n,n*n)
    h = np.diag((delta[:,None]+delta[None,:]).ravel()) + MOVE*(np.eye(n*n)-swap)
    local = [v.T @ p @ v for p in ports]
    b = np.kron(local[0],local[1]) + .41*np.kron(local[2],np.eye(n))
    records = []
    for s in (-.08,-.04,-.02,-.002,0.,.002,.02,.04,.08):
        _,vec=eigh(h-s*b,subset_by_index=(0,0))
        ket=vec[:,0]
        state=(v @ ket.reshape(n,n) @ v.T).reshape(8,8,8,8)
        mm=state.transpose(0,2,1,3).reshape(64,64)
        rho=mm @ mm.T
        left=rho.reshape(8,8,8,8).trace(axis1=1,axis2=3)
        right=rho.reshape(8,8,8,8).trace(axis1=0,axis2=2)
        areas=[]
        for marginal in (left,right):
            rates=[np.trace((np.eye(8)-exchange(3,i,j))@marginal) for i,j in EDGES]
            areas.append(area(rates))
        records.append(dict(bias=s,source_energy_slack=float(ket @ h @ ket),
                            union_completion=-entropy(rho),left_pure_completion=-entropy(left),
                            right_pure_completion=-entropy(right),mutual_information=entropy(left)+entropy(right)-entropy(rho),
                            area_sum=sum(areas)))
    def slope(key,s=.002):
        return (next(r[key] for r in records if r["bias"]==s)-next(r[key] for r in records if r["bias"]==-s))/(2*s)
    check = dict(completion_slope=slope("union_completion"),area_prediction=cal["eta"]*slope("area_sum"),
                 mutual_information_slope=slope("mutual_information"))
    assert abs(check["completion_slope"]-check["area_prediction"])<5.e-8
    return records,check


def main():
    delta,v,ports,gap = cell()
    cal=calibration(v,ports)
    rows=grid_profiles(delta,v,ports,cal)
    pair,check=two_cells(delta,v,ports,cal)
    r=dict(local_gaps=delta.tolist(),smallest_full_cell_gap=gap,port_algebra_error=native_port(),
           reference=cal,profiles=rows,max_absolute_profile_error=max(abs(x["completion"]-x["eta_delta_area"]) for x in rows),
           pair=pair,pair_check=check)
    assert r["port_algebra_error"]<1e-14
    (HERE/"triangle.json").write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
    print(cal,check,r["max_absolute_profile_error"])


if __name__=="__main__":
    with threadpool_limits(1):
        main()
