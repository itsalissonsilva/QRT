"""Full-zone linearized Hartree release and two-site entropy of a matter-pulsed sea."""
import json
import numpy as np
from current import ALPHA, B, BETA, COUPLING, HERE, I, M, gamma


def zone(n, a):
    angles = 2*np.pi*np.fft.fftfreq(n)
    t = np.stack(np.meshgrid(angles, angles, angles, indexing="ij"), -1).reshape(-1,3)
    p = t@np.linalg.inv(B[[0,2,4]].T)/a
    phase = a*p@B.T
    bond = 2*np.sin(phase)
    d = bond@B/(4*a)
    e = np.sqrt((d*d).sum(1)+M*M)
    polarization = 2*(I-(d/e[:,None])[:,:,None]*(d/e[:,None])[:,None,:])
    return p, phase, bond, d, e, polarization


def shear_drive(p, d):
    # Fixed scalar window selects one low-momentum valley, identically for all axes.
    # Smooth compact radial support lies inside the primitive reciprocal parallelepiped.
    radius_squared = (p*p).sum(1)/1.35**2
    window = np.zeros(len(p))
    inside = radius_squared < 1
    window[inside] = np.exp(1-1/(1-radius_squared[inside]))
    return .5*window[:,None]*d[:,[2,1,0]]*np.array([1,0,1])


def susceptibility(n, a, frequencies):
    _, _, bond, _, energy, projection = zone(n,a)
    records = []
    for z in frequencies:
        kernel = (1/(z-2*energy)-1/(z+2*energy))/len(energy)
        chi = np.einsum("nb,nc,nij,n->bicj",bond,bond,projection,kernel,optimize=True).reshape(18,18)
        denominator = np.eye(18)-COUPLING*chi
        records.append(dict(z=[float(np.real(z)),float(np.imag(z))],
                            min_singular=float(np.linalg.svd(denominator,compute_uv=False)[-1]),
                            max_abs_chi=float(np.linalg.norm(chi,ord=2))))
        if z == 0:
            assert np.linalg.eigvalsh(chi)[-1]<0
    return records


def release(n, a, dt, duration=3.):
    p, _, bond, d, energy, projection = zone(n,a)
    spin0 = np.einsum("nij,nj->ni",projection,shear_drive(p,d))
    # tr Gamma delta C for the real tangent (P+ O P- + h.c.)/2.
    # tr(P- Gamma_i P+ Gamma_j)=2*(delta_ij-d_i d_j/E^2).
    def acceleration(spin):
        q = COUPLING*(bond.T@spin)/len(p)
        induced = np.einsum("nij,nj->ni",projection,bond@q)
        return -4*energy[:,None]**2*spin-4*energy[:,None]*induced

    spin, velocity = spin0.copy(), np.zeros_like(spin0)
    accel = acceleration(spin)
    history = []
    count = round(duration/dt)
    for step in range(count+1):
        if step in (0, count//3, 2*count//3, count):
            q = COUPLING*(bond.T@spin)/len(p)
            free = COUPLING*(bond.T@(np.cos(2*energy*(step*dt))[:,None]*spin0))/len(p)
            history.append(dict(t=step*dt,q=q.tolist(),free_q=free.tolist()))
        if step < count:
            velocity += .5*dt*accel
            spin += dt*velocity
            accel = acceleration(spin)
            velocity += .5*dt*accel
    return history


def receiver(n, a):
    p, phase, bond, d, e, _ = zone(n,a)
    minus = (np.eye(4)-(gamma(d)+M*BETA)/e[:,None,None])/2
    o = shear_drive(p,d)
    drive = gamma(o)
    generator = (drive@minus-minus@drive)/2
    tangent = generator@minus-minus@generator
    ell = .5*np.sqrt(np.maximum(0,(o*o).sum(1)-((o*d).sum(1)/e)**2))
    def pure(theta):
        x = theta*ell
        unitary = np.cos(x)[:,None,None]*np.eye(4)+(theta*np.sinc(x/np.pi))[:,None,None]*generator
        return unitary@minus@unitary.conj().swapaxes(1,2)

    step=.0005
    up,down=pure(step),pure(-step)
    def restrict(mat,j):
        onsite = mat.mean(0)
        cross = np.einsum("n,nij->ij",np.exp(-1j*phase[:,j]),mat)/len(p)
        return np.block([[onsite,cross],[cross.conj().T,onsite]])
    def entropy(mat):
        v=np.linalg.eigvalsh(mat)
        assert min(v)>0 and max(v)<1
        return -np.sum(v*np.log(v)+(1-v)*np.log1p(-v))
    result=[]
    for j in (2,3,0):
        c, dc, cp, cm=[restrict(x,j) for x in (minus,tangent,up,down)]
        eig,vec=np.linalg.eigh(c)
        ds=float(np.dot(np.log((1-eig)/eig),np.diag(vec.conj().T@dc@vec).real))
        # Fourier Parseval explicitly contracts every environment mode with the two physical sites.
        embedding=np.concatenate([np.broadcast_to(np.eye(4),(len(p),4,4)),
                                  np.exp(-1j*phase[:,j])[:,None,None]*np.eye(4)],axis=2)/np.sqrt(len(p))
        def exterior_probability(mat):
            restricted=restrict(mat,j)
            x=mat@embedding-embedding@restricted
            return np.einsum("nai,naj->ij",x.conj(),x)
        dh2=(exterior_probability(up)-exterior_probability(down))/(2*step)
        polar_error=np.max(abs(dh2-(dc-c@dc-dc@c)))
        fd=(entropy(cp)-entropy(cm))/(2*step)
        assert abs(fd-ds)<1.e-9 and polar_error<1.e-9
        result.append(dict(edge=j,d_entropy=ds,finite_difference=float(fd),
                           polar_probability_derivative_error=float(polar_error),
                           dC_restricted_norm=float(np.linalg.norm(dc))))
    assert result[0]["d_entropy"]*result[1]["d_entropy"] < 0
    # An exterior block on the *same cut* enters the physical bond current itself.
    # Decompose its derivative into (dW)H and W(dH), retaining all orbital phases.
    def block(mat, displacement):
        return np.einsum("n,nij->ij",np.exp(1j*p@displacement),mat)/len(p)
    def from_block(matrix):
        return 2*np.einsum("kij,ji->k",ALPHA,matrix[:,:4]).imag
    splits=[]
    for sites in ([np.zeros(3)], [np.zeros(3),a*B[2]], [np.zeros(3),a*B[3]]):
        c=np.block([[block(minus,x-y) for y in sites] for x in sites])
        dc=np.block([[block(tangent,x-y) for y in sites] for x in sites])
        lam,vec=np.linalg.eigh(c)
        h=np.sqrt(lam*(1-lam))
        dh2=vec.conj().T@(dc-c@dc-dc@c)@vec
        dh=vec@(dh2/(h[:,None]+h))@vec.conj().T
        hinv=(vec/h)@vec.conj().T
        edges=[]
        for j, b in enumerate(B):
            y=a*b
            if any(np.linalg.norm(y-x)<1.e-10 for x in sites):
                continue
            xblock=np.concatenate([block(minus,y-x) for x in sites],axis=1)
            dxblock=np.concatenate([block(tangent,y-x) for x in sites],axis=1)
            positive=xblock@hinv@dh
            rotation=dxblock-positive
            spin=np.einsum("nij,kji->nk",tangent,ALPHA).real
            direct=bond[:,j]@spin/len(p)
            assert np.max(abs(from_block(positive)+from_block(rotation)-direct))<1.e-12
            edges.append(dict(edge=j,positive_factor_current=from_block(positive).tolist(),
                              partner_current=from_block(rotation).tolist(),direct_current=direct.tolist()))
        splits.append(dict(sites=np.array(sites).tolist(),dH_norm=float(np.linalg.norm(dh)),
                           positive_current_norm=float(np.linalg.norm([s["positive_factor_current"] for s in edges])),
                           total_current_norm=float(np.linalg.norm([s["direct_current"] for s in edges])),
                           min_H=float(min(h)),edges=edges))
    assert splits[0]["dH_norm"]<1.e-12 and splits[0]["total_current_norm"]>1.e-5
    assert min(s["positive_current_norm"] for s in splits[1:])>1.e-6
    return dict(records=result,polar_split=splits)


if __name__ == "__main__":
    a=.8
    frequencies=[0,.5+.1j,.8+.1j]
    spectra=[dict(n=n,records=susceptibility(n,a,frequencies)) for n in (16,26)]
    coarse,fine=[release(16,a,dt) for dt in (.0125,.00625)]
    scale=np.linalg.norm(fine[0]["q"])
    drift=max(np.linalg.norm(np.array(s["q"])-t["q"])/scale for s,t in zip(coarse,fine))
    feedback=max(np.linalg.norm(np.array(s["q"])-s["free_q"])/scale for s in fine)
    assert drift<.001 and feedback>drift
    data=dict(spacing=a,grid=16,release=fine,time_step_error=float(drift),
              feedback_relative_to_initial=float(feedback),response=spectra,
              receivers=[dict(n=n,**receiver(n,a)) for n in (16,26)])
    (HERE/"release.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print("step convergence, resolved feedback",drift,feedback)
    print("receiver",data["receivers"][-1]["records"])
