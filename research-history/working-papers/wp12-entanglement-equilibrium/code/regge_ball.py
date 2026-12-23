"""WP12 supplied-geometry calibration. No quantum spectral prices are measured.

Nested tetrahedral balls; exact space-form distances, or first-order accurate
Riemann-normal metric chord quadrature; independent volume/area/Regge sums.
Run: python code/regge_ball.py (from package directory, or any directory).
"""
from pathlib import Path
from itertools import combinations
import json, csv
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import brentq
from scipy.integrate import quad

OUT = Path(__file__).resolve().parents[1] / 'data'
PAIRS = list(combinations(range(4), 2))
FACES = list(combinations(range(4), 3))

def initial_mesh():
    phi = (1 + np.sqrt(5))/2
    pts = []
    for a in (-1, 1):
        for b in (-phi, phi):
            pts.extend([(0,a,b),(a,b,0),(b,0,a)])
    pts = np.unique(pts, axis=0)
    pts /= np.linalg.norm(pts, axis=1)[:,None]
    faces = ConvexHull(pts).simplices
    pts = np.vstack([pts, [0,0,0]])
    return pts, np.array([list(f)+[12] for f in faces], int)

def topology(tets):
    edges, ei = np.unique(np.sort(tets[:,PAIRS].reshape(-1,2),axis=1),axis=0,return_inverse=True)
    faces, fi, fc = np.unique(np.sort(tets[:,FACES].reshape(-1,3),axis=1),axis=0,return_inverse=True,return_counts=True)
    assert np.all((fc==1)|(fc==2)), 'nonmanifold face'
    boundary = faces[fc==1]
    bedges = {tuple(e) for f in boundary for e in combinations(f,2)}
    is_bd = np.array([tuple(e) in bedges for e in edges])
    emap = {tuple(e):i for i,e in enumerate(edges)}
    face_e = np.array([[emap[tuple(e)] for e in combinations(f,2)] for f in faces])
    return dict(edges=edges,ei=ei.reshape(-1,6),faces=faces,fc=fc,face_e=face_e,is_bd=is_bd)

def refine(pts, tets):
    top=topology(tets)
    new=list(pts)
    mid={}
    for e,bd in zip(top['edges'],top['is_bd']):
        p=pts[e].mean(axis=0)
        if bd: p=p/np.linalg.norm(p)
        mid[tuple(e)]=len(new); new.append(p)
    new=np.array(new)
    out=[]
    for tet in tets:
        a,b,c,d=map(int,tet)
        m=lambda i,j:mid[tuple(sorted((i,j)))]
        ab,ac,ad,bc,bd,cd=m(a,b),m(a,c),m(a,d),m(b,c),m(b,d),m(c,d)
        out.extend([[a,ab,ac,ad],[b,ab,bc,bd],[c,ac,bc,cd],[d,ad,bd,cd]])
        options=[(ab,cd,[ac,ad,bd,bc]),(ac,bd,[ab,ad,cd,bc]),(ad,bc,[ab,ac,cd,bd])]
        u,v,ring=min(options,key=lambda q:np.linalg.norm(new[q[0]]-new[q[1]]))
        out.extend([[u,v,ring[i],ring[(i+1)%4]] for i in range(4)])
    return new,np.array(out,int)

def spaceform_lengths(pts,edges,r,k):
    p,q=pts[edges[:,0]]*r,pts[edges[:,1]]*r
    if k==0: return np.linalg.norm(p-q,axis=1)
    rp,rq=np.linalg.norm(p,axis=1),np.linalg.norm(q,axis=1)
    np_=np.divide(p,rp[:,None],out=np.zeros_like(p),where=rp[:,None]>0)
    nq=np.divide(q,rq[:,None],out=np.zeros_like(q),where=rq[:,None]>0)
    a,b=np.sqrt(abs(k))*rp,np.sqrt(abs(k))*rq
    if k>0:
        yp=np.column_stack([np.cos(a),np.sin(a)[:,None]*np_])
        yq=np.column_stack([np.cos(b),np.sin(b)[:,None]*nq])
        return 2/np.sqrt(k)*np.arcsin(np.clip(np.linalg.norm(yp-yq,axis=1)/2,0,1))
    cm1=2*np.sinh((a-b)/2)**2+np.sinh(a)*np.sinh(b)*(1-np.einsum('ij,ij->i',np_,nq))
    return 2/np.sqrt(-k)*np.arcsinh(np.sqrt(np.maximum(cm1/2,0)))

def rnc_lengths(pts,edges,r,eps,ric=(2,2,2),b=0):
    """g=I-R_ikjl x^k x^l/3*(1+b*r^2). Radial lines are geodesics.
    Straight-segment length has correct FIRST variation of geodesic distance.
    Central epsilon differences remove second-order path errors.
    """
    p,q=pts[edges[:,0]]*r,pts[edges[:,1]]*r
    v=q-p; vv=np.einsum('ij,ij->i',v,v); ric=np.array(ric)*eps
    z,w=np.polynomial.legendre.leggauss(8)
    length=np.zeros(len(edges))
    for t,wt in zip((z+1)/2,w/2):
        x=p+t*v
        xx=np.einsum('ij,ij->i',x,x); vx=np.einsum('ij,ij->i',v,x)
        xrx=np.einsum('ij,j,ij->i',x,ric,x)
        vrv=np.einsum('ij,j,ij->i',v,ric,v)
        vrx=np.einsum('ij,j,ij->i',v,ric,x)
        hv=-(vv*xrx+xx*vrv-2*vx*vrx-ric.sum()/2*(vv*xx-vx*vx))/3*(1+b*xx)
        assert np.all(vv+hv>0)
        length+=wt*np.sqrt(vv+hv)
    return length

def observables(tets,top,L):
    ls=L[top['ei']]
    ds=np.zeros((len(tets),4,4))
    for z,(i,j) in enumerate(PAIRS): ds[:,i,j]=ds[:,j,i]=ls[:,z]**2
    G=(ds[:,0,1:,None]+ds[:,0,None,1:]-ds[:,1:,1:])/2
    eig=np.linalg.eigvalsh(G)
    if eig.min()<=0: raise ValueError('non-Euclidean tetrahedron')
    X=np.zeros((len(tets),4,3)); X[:,1:]=np.linalg.cholesky(G)
    vol=np.sqrt(np.linalg.det(G))/6
    angles=[]
    for i,j in PAIRS:
        a,b=[v for v in range(4) if v not in (i,j)]
        axis=X[:,j]-X[:,i]; axis/=np.linalg.norm(axis,axis=1)[:,None]
        u=X[:,a]-X[:,i]; v=X[:,b]-X[:,i]
        u-=np.einsum('ij,ij->i',u,axis)[:,None]*axis
        v-=np.einsum('ij,ij->i',v,axis)[:,None]*axis
        cos=np.einsum('ij,ij->i',u,v)/np.linalg.norm(u,axis=1)/np.linalg.norm(v,axis=1)
        angles.append(np.arccos(np.clip(cos,-1,1)))
    angles=np.array(angles).T
    asum=np.bincount(top['ei'].ravel(),weights=angles.ravel(),minlength=len(L))
    bd=top['is_bd']; deficit=np.where(bd,np.pi,2*np.pi)-asum
    qint=float(L[~bd]@deficit[~bd]); qbd=float(L[bd]@deficit[bd])
    fl=L[top['face_e']]; s=fl.sum(axis=1)/2
    areas=np.sqrt(np.maximum(s*np.prod(s[:,None]-fl,axis=1),0))
    area=float(areas[top['fc']==1].sum())
    v1tet=float(np.sum(ls*(np.pi-angles))/(2*np.pi))
    alt=v1tet-float(fl.sum()/2)+float(L.sum())
    quality=6*np.sqrt(2)*vol/ls.max(axis=1)**3
    weighted=float((L[~bd]*deficit[~bd])@top.get('weights',np.ones(len(L)))[~bd])
    return dict(volume=float(vol.sum()),area=area,qint=qint,qboundary=qbd,qweighted=weighted,
                spectral_interior=qint/(2*np.pi),alternating=alt,
                identity_error=2*np.pi*alt-qint-qbd,
                min_quality=float(quality.min()),max_edge=float(L.max()),
                min_gram_eigenvalue=float(eig.min()))

def fixed_volume(pts,tets,top,ell,length_fn):
    target=4*np.pi*ell**3/3
    def calc(r): return observables(tets,top,length_fn(r))
    rad=brentq(lambda r:calc(r)['volume']-target,.7*ell,1.5*ell,xtol=2e-13)
    o=calc(rad);o['radius']=rad;o['volume_target']=target
    return o

def continuum_spaceform(k,ell):
    def s(r): return np.sin(np.sqrt(k)*r)/np.sqrt(k) if k>0 else np.sinh(np.sqrt(-k)*r)/np.sqrt(-k) if k<0 else r
    vol=lambda r:4*np.pi*quad(lambda t:s(t)**2,0,r,epsabs=1e-13)[0]
    r=brentq(lambda r:vol(r)-4*np.pi*ell**3/3,.5*ell,1.5*ell)
    area=4*np.pi*s(r)**2
    q=3*k*vol(r)
    delta=area-4*np.pi*ell**2
    return dict(k=k,ell=ell,radius=r,area=area,delta_area=delta,qint=q,
                residual=delta+ell*q/5,
                relative_residual=(delta+ell*q/5)/abs(ell*q/5) if k else 0)

def radial_weights(pts,top,r):
    p,q=pts[top['edges'][:,0]]*r,pts[top['edges'][:,1]]*r
    mean_r2=(np.einsum('ij,ij->i',p,p)+np.einsum('ij,ij->i',p,q)+np.einsum('ij,ij->i',q,q))/3
    return (r*r-mean_r2)/(2*r)

def run(maxlevel=4):
    OUT.mkdir(exist_ok=True)
    rows=[]; linear=[]
    pts,tets=initial_mesh()
    for level in range(maxlevel+1):
        top=topology(tets)
        base=fixed_volume(pts,tets,top,1,lambda r:spaceform_lengths(pts,top['edges'],r,0))
        top['weights']=radial_weights(pts,top,base['radius'])
        base=observables(tets,top,spaceform_lengths(pts,top['edges'],base['radius'],0))|{'radius':base['radius']}
        for k in (-.03,-.01,0,.01,.03):
            o=fixed_volume(pts,tets,top,1,lambda r:spaceform_lengths(pts,top['edges'],r,k))
            da=o['area']-base['area'];dq=o['qint']-base['qint']; pred=-dq/5
            row=dict(level=level,n_tets=len(tets),n_vertices=len(pts),k=k,**o,
                     delta_area=da,area_prediction=pred,residual=da-pred,
                     weighted_residual=da+o['qweighted']-base['qweighted'],
                     relative_residual=(da-pred)/abs(pred) if k else 0,
                     curvature_relative_error=(o['qint']/(4*np.pi*k)-1) if k else 0)
            rows.append(row)
        # Fixed-volume first variations: amplitude and anisotropy held out from normalization.
        for model,ric,b in [('isotropic',(2,2,2),0),('anisotropic',(1,2,3),0),('nonconstant',(2,2,2),1),('tracefree',(-1,0,1),0)]:
            for ell in ((1,.5,.25) if model=='nonconstant' else (1,)):
                top['weights']=radial_weights(pts,top,ell*base['radius'])
                eps=2e-4
                vals=[]
                for sign in (-1,1):
                    vals.append(fixed_volume(pts,tets,top,ell,lambda r:rnc_lengths(pts,top['edges'],r,sign*eps,ric,b)))
                dA=(vals[1]['area']-vals[0]['area'])/(2*eps)
                dQ=(vals[1]['qint']-vals[0]['qint'])/(2*eps)
                dQw=(vals[1]['qweighted']-vals[0]['qweighted'])/(2*eps)
                # exact linearized continuum expressions for these RNC metrics
                dAref=-4*np.pi/5*ell**4-20*np.pi/21*b*ell**6 if model!='tracefree' else 0
                dQref=4*np.pi*ell**3+20*np.pi/3*b*ell**5 if model!='tracefree' else 0
                linear.append(dict(level=level,n_tets=len(tets),model=model,ell=ell,epsilon=eps,
                    dA=dA,dQ=dQ,prediction=-ell*dQ/5,residual=dA+ell*dQ/5,
                    dQweighted=dQw,weighted_residual=dA+dQw,
                    relative_residual=(dA+ell*dQ/5)/(abs(ell*dQ/5)) if abs(dQ)>1e-6 else None,
                    continuum_dA=dAref,continuum_dQ=dQref,
                    continuum_residual=dAref+ell*dQref/5,
                    curvature_error=dQ-dQref))
        print(f'level={level} tets={len(tets)} quality={base["min_quality"]:.4g} positive residual={rows[-1]["relative_residual"]:.4g}',flush=True)
        if level<maxlevel:pts,tets=refine(pts,tets)
    for name,rs in [('regge_balls',rows),('regge_linear_response',linear)]:
        (OUT/(name+'.json')).write_text(json.dumps(rs,indent=2)+'\n')
        with (OUT/(name+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
    smooth=[continuum_spaceform(k,ell) for ell in (1,.5,.25) for k in (-.1,-.03,-.01,0,.01,.03,.1)]
    (OUT/'regge_continuum.json').write_text(json.dumps(smooth,indent=2)+'\n')
    assert max(abs(r['identity_error']) for r in rows)<1e-8
    assert max(abs(r['volume']-r['volume_target']) for r in rows)<1e-10
    assert all(r['min_quality']>.01 for r in rows)
    assert abs(rows[-1]['curvature_relative_error'])<abs(rows[4]['curvature_relative_error'])
    assert abs(rows[-1]['relative_residual'])<abs(rows[4]['relative_residual'])
    return rows,linear

if __name__=='__main__':run()
