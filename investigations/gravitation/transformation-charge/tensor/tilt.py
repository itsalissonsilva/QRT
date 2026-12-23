"""Native unequal-time vacuum receiver on the half-filled cubic pi-flux band."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


def hopping(length, kx, ky):
    px, py, z = np.indices((2, 2, length)).reshape(3, -1)
    a = np.arange(4*length)
    shape = (len(a), len(a))
    hx, hy, hz = (np.zeros(shape) for _ in range(3))
    hx[a, a+(1-2*px)*(2*length)] = -2*np.cos(kx)
    hy[a, a+(1-2*py)*length] = -2*np.cos(ky)*(-1.)**px
    j = a-z+(z+1)%length
    hz[a, j] = -(-1.)**(px+py)*np.where(z == length-1,-1.,1.)
    return hx, hy, hz+hz.T


def ball(length, radius, beta, axis, offset):
    grid=np.indices((length,)*3).reshape(3,-1).T
    center=np.full(3,length//2,dtype=float)
    center[2]+=offset
    displacement=grid-center
    dist=(displacement**2).sum(axis=1)-beta**2*displacement[:,axis]**2
    selected=dist<radius**2
    xyz=grid[selected]
    times=beta*displacement[selected,axis]/2
    idx=(2*(xyz[:,0]%2)+xyz[:,1]%2)*length+xyz[:,2]
    return xyz,times,idx


def compress(spec, aperture):
    e, u, kx, ky, n=spec
    xyz,times,idx=aperture
    phases=np.exp(1j*(kx*xyz[:,0]+ky*xyz[:,1]))/n
    return u[idx]*phases[:,None]*np.exp(-1j*times[:,None]*e)


def integrate_ball(dz,radius,center,interpolation):
    # Integral in observer coordinates, after the two transverse integrations.
    nodes,weights=np.polynomial.legendre.leggauss(80)
    coordinates=center+radius*nodes
    if interpolation=="local":
        values=np.interp(coordinates,np.arange(len(dz)),dz,period=len(dz))
    else:
        k=2*np.pi*np.fft.fftfreq(len(dz))
        values=(np.exp(1j*coordinates[:,None]*k)@np.fft.fft(dz)/len(dz)).real
    return np.pi*radius**4/4 * (weights @ ((1-nodes**2)**2 * values))


def entropy_from_pair(p):
    return float(np.sum(-p*np.log(p)-(1-p)*np.log1p(-p)))


def flat_completion(reference_bond):
    edges=np.array([12,16,24])
    slabs=[]
    for normal in range(3):
        perm=[i for i in range(3) if i!=normal]+[normal]
        nx,ny,nz=edges[perm]
        ent=0.
        energy=np.zeros(3)
        for ix in range(nx//2):
            for iy in range(ny//2):
                kx,ky=2*np.pi*(ix+.5)/nx-np.pi/2,2*np.pi*(iy+.5)/ny-np.pi/2
                ops=hopping(nz,kx,ky)
                e,u=eigh(sum(ops),driver="evd")
                occ=u[:,e<0]
                p=occ@occ.T
                mask=np.tile(np.arange(nz)<nz//2,4)
                vals=eigh(p[np.ix_(mask,mask)],eigvals_only=True)
                vals=vals[(vals>1e-14)&(vals<1-1e-14)]
                ent+=entropy_from_pair(vals)
                energy+=[np.sum(op*p) for op in ops]
        # Independently measured local signed bond coherences on this anisotropic torus.
        bond=-energy/(2*np.prod(edges))
        scales=reference_bond/bond
        area=2*nx*ny*scales[0]*scales[1]
        vol=np.prod(edges)*np.prod(scales)/2
        slabs.append(dict(normal=normal,area=area,volume=vol,conditional_entropy=-ent))
    slope=lambda i,j:(slabs[i]["conditional_entropy"]-slabs[j]["conditional_entropy"])/(slabs[i]["area"]-slabs[j]["area"])
    assert np.ptp([s["volume"] for s in slabs])<1e-7
    return dict(reference_edges=edges.tolist(),half_slabs=slabs,flat_eta=slope(0,2),other_slopes=[slope(0,1),slope(1,2)])


def tilted_area(row,box,eta):
    beta,radius=row["beta"],row["radius"]
    z0=box["length"]//2+row["offset_z"]
    b=box["port"]["axial_coherence"]
    nodes,weights=np.polynomial.legendre.leggauss(80)
    dz=np.array(box["stress_difference"])
    a=np.interp(z0+radius*nodes,np.arange(len(dz)),dz,period=len(dz))/(2*b)
    # Background-flat local route metric. For x tilt tr(delta h')=gamma² beta² a.
    # Integrating W(z) a'' by parts twice avoids curvature differentiation at lattice knots.
    sign=1 if row["axis"]==0 else -1
    area=sign*beta**2/(2*(1-beta**2))*np.pi*radius**2*(weights@((3*nodes**2-1)*a))
    return dict(area_slope=area,flat_completion_prediction=eta*area,
                balance_defect=row["modular_slope"]+eta*area)


def dense_check(row):
    length=8
    grid=np.indices((length,)*3)
    label=np.arange(length**3).reshape((length,)*3)
    edges=[]
    for axis in range(3):
        edge=np.zeros((length**3,length**3))
        sign=(-1.)**grid[:axis].sum(axis=0)*np.where(grid[axis]==length-1,-1.,1.)
        edge[label.ravel(),np.roll(label,-1,axis=axis).ravel()]=-sign.ravel()
        edges.append(edge+edge.T)
    e,u=eigh(sum(edges),driver="evd")
    s=np.array(row["source"])[grid[2].ravel()]
    drive=s[:,None]*(edges[0]-edges[1])
    ap=ball(length,2.4,.6,0,0)
    xyz,times,_=ap
    w=u[label[tuple(xyz.T)]]*np.exp(-1j*times[:,None]*e)
    gram,basis=eigh(w@w.conj().T)
    w=((basis/np.sqrt(gram))@basis.conj().T)@w
    left,right=w[:,e<0],w[:,e>0]
    p,basis=eigh(left@left.conj().T)
    k=(basis*(np.log1p(-p)-np.log(p)))@basis.conj().T
    de=-(u[:,e>0].T@drive@u[:,e<0])/(e[e>0,None]-e[e<0])
    slope=float(2*np.trace(k@right@de@left.conj().T).real)
    predicted=row["balls"][5]
    assert abs(gram[0]-predicted["gram_min"])<1e-12 and abs(slope-predicted["modular_slope"])<1e-10
    return dict(dense_slope=slope,magnetic_slope=predicted["modular_slope"],dense_gram_min=gram[0])


def rail_check():
    # Two independently prepared half-filled four-site chains in a single Fock ordering.
    from itertools import combinations
    h=-np.diag(np.ones(3),1)-np.diag(np.ones(3),-1)
    _,u=eigh(h)
    occupied=np.zeros((8,4))
    occupied[:4,:2]=u[:,:2]
    occupied[4:,2:]=u[:,:2]
    vac=np.zeros(256)
    for sites in combinations(range(8),4):
        vac[sum(1<<s for s in sites)]=np.linalg.det(occupied[list(sites)])
    def added(site):
        out=np.zeros_like(vac)
        for mask,amp in enumerate(vac):
            if not (mask>>site)&1:
                out[mask|(1<<site)]=(-1)**((mask&((1<<site)-1)).bit_count())*amp
        return out
    terminal=np.array([[added(1+4*r)@added(4*s)/2 for s in range(2)] for r in range(2)])
    success=float(np.trace(terminal.T@terminal)/2)
    conditional_fidelity=float(np.trace(terminal)**2/(4*success))
    expected=float((u[1,:2]@u[0,:2])**2/4)
    assert abs(conditional_fidelity-1)<1e-12 and abs(success-expected)<1e-13
    return dict(heralded_matrix=terminal.tolist(),probability=success,
                conditional_bell_fidelity=conditional_fidelity,predicted_probability=expected)


def run_box(length, settings, finite_checks=False):
    nq=length//2
    assert length%4==0
    momenta=2*np.pi*(np.arange(nq)+.5)/length - np.pi/2
    z=np.arange(length)
    distance=np.minimum(z,length-z)
    # Smooth compact source at z=0, outside the whole measuring region.
    width=length/8+.01
    source=np.zeros(length)
    inside=distance<width
    v=distance[inside]/width
    source[inside]=np.exp(-v*v/(1-v*v))
    specs=[]
    for radius,beta,axis,offset in settings:
        ap=ball(length,radius,beta,axis,offset)
        shape=(len(ap[0]),len(ap[0]))
        names=["gram","cov","tangent","plus","minus"]
        if finite_checks:
            names += [base+"_"+sign for base in ("physical","reference","gram") for sign in ("plus","minus")]
        mats={name:np.zeros(shape,complex) for name in names}
        specs.append((ap,mats))
    # Axial bond and direct diagonal endpoint readouts at receiver z.
    dz=np.zeros(length)
    xbond=np.zeros(length)
    iso=np.zeros(length)
    diagonal=0j
    ddiagonal=0j
    step=.001
    for kx in momenta:
        for ky in momenta:
            hx,hy,hz=hopping(length,kx,ky)
            h=hx+hy+hz
            drive=(hx-hy)*np.tile(source,4)[:,None]
            e,u=eigh(h,driver="evd")
            filled=e<0
            a,b=u[:,filled],u[:,~filled]
            tangent=-(b.T@drive@a)/(e[~filled,None]-e[filled])
            cross=b@tangent@a.T
            dp=cross+cross.T
            p=a@a.T
            weight=1/(4*nq**2)
            for target,op,state in ((dz,hx-hy,dp),(iso,hx+hy+hz,dp),(xbond,hx,p)):
                target+=weight*np.einsum("ij,ij->i",op,state).reshape(4,length).sum(axis=0)
            diag_phase=np.exp(1j*(kx+ky))/nq**2
            diagonal+=p[z.size//2,3*length+z.size//2]*diag_phase
            ddiagonal+=dp[z.size//2,3*length+z.size//2]*diag_phase
            if finite_checks:
                shifted=[]
                for sign in (1,-1):
                    es,us=eigh(h+sign*step*drive,driver="evd")
                    shifted.append((es,us,u.T@us[:,es<0],us.T@a))
            for ap,mats in specs:
                w=compress((e,u,kx,ky,nq),ap)
                left,right=w[:,filled],w[:,~filled]
                mats["gram"]+=w@w.conj().T
                mats["cov"]+=left@left.conj().T
                x=right@tangent@left.conj().T
                mats["tangent"]+=x+x.conj().T
                if finite_checks:
                    for key,(es,us,orb,original) in zip(("plus","minus"),shifted):
                        v=w@orb
                        mats[key]+=v@v.conj().T
                        ws=compress((es,us,kx,ky,nq),ap)
                        vs=ws[:,es<0]
                        vr=ws@original
                        mats["gram_"+key]+=ws@ws.conj().T
                        mats["physical_"+key]+=vs@vs.conj().T
                        mats["reference_"+key]+=vr@vr.conj().T
    rows=[]
    for (radius,beta,axis,offset),(ap,mats) in zip(settings,specs):
        lam,vec=eigh(mats["gram"])
        whitener=(vec/np.sqrt(lam))@vec.conj().T
        def canonical(key):
            return whitener@mats[key]@whitener
        c,vec=eigh(canonical("cov"))
        assert lam[0]>.05 and min(c[0],1-c[-1])>1e-11
        k=(vec*(np.log1p(-c)-np.log(c)))@vec.conj().T
        response=float(np.trace(k@canonical("tangent")).real)
        sign=1 if axis==0 else -1
        factor=sign*np.pi*beta**2/(2*(1-beta**2))
        prediction=factor*integrate_ball(dz,radius,length//2+offset,"local")
        # (2 pi / c) * gamma^2 beta^2 * delta D / 2, c=2.
        row=dict(radius=radius,beta=beta,axis=axis,offset_z=offset,sites=len(c),
                 time_span=float(np.ptp(ap[1])),gram_min=lam[0],gram_max=lam[-1],
                 occupation_margin=min(c[0],1-c[-1]),modular_slope=response,
                 conformal_stress_prediction=prediction, calibrated_ratio=response/prediction if beta else None,
                 fourier_interpolation=factor*integrate_ball(dz,radius,length//2+offset,"spectral"))
        if finite_checks:
            row["entropy_finite_difference"]=(entropy_from_pair(eigh(canonical("plus"),eigvals_only=True))
                                  -entropy_from_pair(eigh(canonical("minus"),eigvals_only=True)))/(2*step)
            assert abs(row["entropy_finite_difference"]-response)<2e-8
            for protocol in ("physical","reference"):
                values=[]
                for key in ("plus","minus"):
                    eig,basis=eigh(mats["gram_"+key])
                    white=(basis/np.sqrt(eig))@basis.conj().T
                    p=eigh(white@mats[protocol+"_"+key]@white,eigvals_only=True)
                    values.append(entropy_from_pair(p))
                row[protocol+"_transported_slope"]=(values[0]-values[1])/(2*step)
            row["matched_difference"]=row["physical_transported_slope"]-row["reference_transported_slope"]
            assert abs(row["matched_difference"]-response)<2e-8
        rows.append(row)
    iz=length//2
    coherence=-xbond[iz]/2
    slope=-dz[iz]/4
    return dict(length=length,source=source.tolist(),stress_difference=dz.tolist(),
                scalar_energy_error=float(np.max(abs(iso))),balls=rows,
                port=dict(axial_coherence=coherence,dx=slope,dy=-slope,
                          axial_attempt_price=4/coherence**2,
                          axial_price_x_slope=-8*slope/coherence**3,
                          diagonal_coherence=abs(diagonal),diagonal_coherence_slope=abs(ddiagonal)))


def run():
    settings=[(r,b,0,0) for r in (1.8,2.4) for b in (0.,.35,.6)]
    settings += [(2.4,.6,1,0),(2.4,-.6,0,0),(2.4,.6,0,1)]
    rows=[]
    for length in (8,12,16,24):
        add=[(3.2,.6,0,0),(3.6,.6,0,0)] if length>=16 else []
        if length==24:
            add.append((4.3,.6,0,0))
        rows.append(run_box(length,settings+add,length<=12))
    for row in rows:
        b=row["balls"]
        assert abs(b[5]["modular_slope"]+b[6]["modular_slope"])<2e-10
        assert abs(b[5]["modular_slope"]-b[7]["modular_slope"])<2e-10
        assert max(abs(b[i]["modular_slope"]) for i in (0,3))<2e-10
        assert row["scalar_energy_error"]<1e-10
    flat=flat_completion(rows[-1]["port"]["axial_coherence"])
    # The reference length of one lattice step is fixed exactly in the 24^3 comparison.
    for row in rows[-1]["balls"]:
        row["local_route_metric_comparison"]=tilted_area(row,rows[-1],flat["flat_eta"])
    return dict(boxes=rows,direct_check=dense_check(rows[0]),fock_rail_check=rail_check(),
                fixed_volume_flat_completion=flat)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        result=run()
    raw=json.dumps(result,indent=2,allow_nan=False)
    if args.write: Path(__file__).with_suffix(".json").write_text(raw+"\n",encoding="utf-8")
    print(raw)
