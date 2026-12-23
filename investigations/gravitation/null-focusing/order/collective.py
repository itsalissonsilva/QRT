"""Polar spinor condensate. Microscopic band, texture stiffness, vacuum covariance."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from threadpoolctl import threadpool_limits

GAMMA = .6
FILLING = 256.
GN = 1 / FILLING
GS = 4 / FILLING
I = np.eye(3)


def matrices(p, angle, cubic=False, pin=0.):
    direction = np.array([np.sin(angle), 0., np.cos(angle)])
    long = np.outer(direction, direction)
    v = np.sin(p) if cubic else p
    norm = np.sum((2*np.sin(p/2) if cubic else p)**2, axis=-1)
    kinetic = (norm[..., None, None]*I + GAMMA*v[..., :, None]*v[..., None, :])/2
    return kinetic + 2*GN*FILLING*long + pin*I, kinetic + 2*GS*FILLING*(I-long) + pin*I


def spectral(mat, power):
    eig, basis = np.linalg.eigh(mat)
    return (basis * eig[..., None, :]**power) @ basis.swapaxes(-1,-2)


def bands(p, angle, cubic=False, pin=0.):
    a,b = matrices(p, angle, cubic, pin)
    root = spectral(b, .5)
    return np.sqrt(np.maximum(np.linalg.eigvalsh(root @ a @ root), 0))


def stationary_beam_vertex(p, q):
    # Two degenerate Bogoliubov modes form a standing transverse intensity pattern.
    # Keep a common Cartesian spin basis when differentiating the native interaction.
    cross=np.outer(I[0],I[2])+np.outer(I[2],I[0])
    def oscillator(s):
        k=np.array([p/np.sqrt(2),s*q/2,p/np.sqrt(2)])
        a,b=matrices(k,0.)
        root=spectral(b,.5)
        nu, vec=np.linalg.eigh(root@a@root)
        omega=np.sqrt(nu[0]); v=vec[:,0]
        pos=root@v/np.sqrt(2*omega)
        mom=np.linalg.solve(root,v)*np.sqrt(omega/2)
        sign=np.sign(mom[2])
        return omega,sign*pos,sign*mom
    omega,z1,w1=oscillator(1)
    _,z2,w2=oscillator(-1)
    torque=2*FILLING*(GN*z1@cross@z2-GS*w1@cross@w2)
    return omega,float(torque)


def shear_bench():
    rows = []
    delta = .0002
    for p in [.64,.32,.16,.08,.04,.02]:
        k = np.array([p, 0., p])/np.sqrt(2)
        predicted = np.sqrt(k @ k + GAMMA*k[2]**2)
        observed = bands(k, 0.)[0]
        torque = (bands(k, delta)[0]-bands(k, -delta)[0])/(2*delta)
        # Energy flux in canonical proper coordinates, per unit material density of quanta.
        ideal_stress = (1+GAMMA)*k[0]*k[2]/predicted
        # Reconstruct inverse acoustic metric by polarization of measured phase velocities squared.
        ex,ez = I[0],I[2]
        def mixed_metric(angle):
            wx,wz,wp = [bands(p*vec,angle)[0]**2/p**2 for vec in (ex,ez,(ex+ez)/np.sqrt(2))]
            cross = wp - (wx+wz)/2
            return np.linalg.inv([[wx,cross],[cross,wz]])[0,1]
        hprime = (mixed_metric(delta)-mixed_metric(-delta))/(2*delta)
        # Independent texture helix energy and finite-difference force balance measured below.
        residue_R_over_T = -np.sqrt(1+GAMMA)*hprime*torque/(2*FILLING*ideal_stress)
        rows.append(dict(p=p,omega=observed,other_frequencies=bands(k,0.).tolist()[1:],
                         acoustic_omega=predicted,torque=torque,acoustic_torque=GAMMA*k[0]*k[2]/predicted,
                         proper_shear_per_material_quasiparticle_density=ideal_stress,metric_shear_slope=hprime,
                         ricci_over_shear=residue_R_over_T))
    return rows


def texture_solve():
    # Translation-invariant hopping evaluated on normalized neighboring real spinors.
    # The director sector is selected by its mean orientation only.
    lengths=[48,96,192,384,768]
    p=.20
    k=np.array([p,0,p])/np.sqrt(2)
    delta=.0002
    tau=(bands(k,delta)[0]-bands(k,-delta)[0])/(2*delta)
    rows=[]
    for length in lengths:
        y=np.arange(length)
        q=2*np.pi/length
        mode=np.cos(q*y)
        # Assemble Hessian directly from spinor kinetic links.
        d=np.eye(length)-np.roll(np.eye(length),1,axis=1)
        hessian=FILLING*d.T@d
        omega,vertex=stationary_beam_vertex(p,q)
        solution=np.linalg.solve(hessian+np.ones((length,length))/length,-vertex*mode)
        flat_twist_cost=FILLING*(4*np.sin(q/2)**2)
        amplitude=float(2*np.dot(solution, mode)/length)
        rows.append(dict(length=length, q=q, texture_static_eigenvalue=flat_twist_cost,
                         shear_angle_per_occupation=amplitude, ir_residue=-q*q*amplitude/tau,
                         analytic_limit=1/FILLING, independent_uniform_torque=tau,
                         interference_torque=vertex, stationary_beam_frequency=omega,
                         scalar_compressibility_inverse=GN+(4*np.sin(q/2)**2)/(4*FILLING),
                         scalar_density_ir_factor=q*q/(GN+(4*np.sin(q/2)**2)/(4*FILLING))))
    return rows


def gaussian_observations(size, pin):
    ks=2*np.pi*np.fft.fftfreq(size)
    k=np.stack(np.meshgrid(ks,ks,ks,indexing="ij"),axis=-1)
    a,b=matrices(k,0.,True,pin)
    root=spectral(b,.5)
    invroot=spectral(b,-.5)
    x=.5*root@spectral(root@a@root,-.5)@root
    y=.5*invroot@spectral(root@a@root,.5)@invroot
    density_depletion=(np.trace(x+y,axis1=-2,axis2=-1)-3).mean()/2
    # A weak spin-independent pin on the fluctuation quadratures regularizes the three uniform modes.
    slopes={}
    for axis in [0,2]:
        length=size//2
        offsets=(np.arange(length)[:,None]-np.arange(length))%size
        def kernels(cov):
            return np.fft.ifft(np.moveaxis(cov,axis,0),axis=0)
        tx,ty=kernels(x),kernels(y)
        entropy=0.
        for j in range(size):
            for l in range(size):
                def restricted(t):
                    return t[:,j,l][offsets].transpose(0,2,1,3).reshape(3*length,3*length)
                X,P=restricted(tx),restricted(ty)
                L=np.linalg.cholesky(P)
                sym=np.sqrt(np.maximum(.25,np.linalg.eigvalsh(L.conj().T@X@L)))
                n=sym-.5
                pos=n>1e-13
                entropy+=np.sum((1+n[pos])*np.log1p(n[pos])-n[pos]*np.log(n[pos]))
        proper_area=2*size**2 / (np.sqrt(1+GAMMA) if axis==0 else 1.)
        slopes["xz"[axis//2]]=dict(slab_entropy_nats=float(entropy),two_geometric_face_area=proper_area,
                                      pure_conditional_entropy_per_area=float(-entropy/proper_area))
    return dict(size=size,pin=pin,depletion_fraction=float(density_depletion/FILLING),orientations=slopes)


def cubic_pinning(size):
    ks=2*np.pi*(np.arange(size)+.5)/size-np.pi
    k=np.stack(np.meshgrid(ks,ks,ks,indexing="ij"),axis=-1)
    a=.02
    def vacuum_energy(theta):
        return bands(k,theta,True).sum(axis=-1).mean()*.5
    base=vacuum_energy(0.)
    return dict(size=size,one_loop_tilt_stiffness=float((vacuum_energy(a)+vacuum_energy(-a)-2*base)/a**2),
                diagonal_minus_axial=float(vacuum_energy(np.pi/4)-base))


def fixed_volume_test():
    # Direct area and volume changes on the observer's round reference ball.
    # A first-order shape displacement cancels by constant mean curvature.
    u,weight=np.polynomial.legendre.leggauss(32)
    angle=np.arange(48)*2*np.pi/48
    U,F=np.meshgrid(u,angle,indexing='ij')
    sky=np.stack([np.sqrt(1-U*U)*np.cos(F),U,np.sqrt(1-U*U)*np.sin(F)],axis=-1)
    angular_weight=weight[:,None]*2*np.pi/48
    q=.04
    response=GAMMA**2/(2*FILLING*(1+GAMMA)**1.5)
    H=(np.outer(I[0],I[2])+np.outer(I[2],I[0]))*2*response/q**2
    rows=[]
    for radius,center_y in [(12.,0.),(12.,16.),(24.,0.)]:
        radii=radius*(1+u)/2
        wr=radius*weight/2
        def field(r):
            return np.cos(q*(center_y+r*U))
        surface=field(radius)
        volume=sum(w*r*r*np.sum(angular_weight*field(r)) for w,r in zip(wr,radii))
        lapse=sum(w*r*r*(radius**2-r*r)/(2*radius)*np.sum(angular_weight*field(r)) for w,r in zip(wr,radii))
        for speed,sign in [(0.,1),(.25,1),(.25,-1)]:
            n=np.array([1.,0.,float(sign)])/np.sqrt(2)
            gamma_b=1/np.sqrt(1-speed**2)
            M=I+(gamma_b-1)*np.outer(n,n)
            induced=M.T@H@M
            radial=np.einsum('...i,ij,...j->...',sky,induced,sky)
            area=.5*radius**2*np.sum(angular_weight*surface*(np.trace(induced)-radial))
            correction=-np.trace(induced)*volume/radius
            flux_integral=sign*gamma_b**2*speed**2*lapse
            rows.append(dict(radius=radius,center_y=center_y,speed=speed,diagonal_sign=sign,
                             raw_area=area,volume_adjustment=correction,fixed_volume_area=area+correction,
                             integrated_stress_uu=flux_integral,predicted_area=-response*flux_integral))
    return rows


def retarded_texture():
    # Step of the weak, initially absent standing-beam torque. The augmented third
    # coordinate integrates its constant forcing, including finite spin inertia.
    rows=[]
    for length in (96,192,384,768):
        q=2*np.pi/length
        qhat=2*np.sin(q/2)
        A,B=matrices(np.array([0.,q,0.]),0.,cubic=True)
        torque=stationary_beam_vertex(.2,q)[1]
        generator=np.array([[0.,B[0,0],0.],[-A[0,0],0.,-torque/np.sqrt(2*FILLING)],[0.,0.,0.]])
        for fraction in (.0625,.125,.25):
            time=fraction*length
            angle=(expm(time*generator)@np.array([0.,0.,1.]))[0]/np.sqrt(2*FILLING)
            static=-torque/(FILLING*qhat**2)
            rows.append(dict(length=length,duration_over_length=fraction,angle=float(angle),
                             fraction_of_static=float(angle/static),acoustic_prediction=1-np.cos(4*np.pi*fraction)))
    return rows


if __name__=="__main__":
    with threadpool_limits(1):
        data=dict(parameters=dict(gamma=GAMMA,density=FILLING,spin_contact=GS,density_contact=GN,hbar=1,mass=1),
                  shear=shear_bench(), static=texture_solve(),
                  gaussian_flat=[gaussian_observations(n, pin) for n,pin in [(8,.001),(12,.001),(16,.001),(16,.0001),(24,.0001)]],
                  cubic_one_loop=[cubic_pinning(n) for n in [12,20,32,48]],fixed_volume=fixed_volume_test(),
                  retarded=retarded_texture(),
                  ricci_over_shear_continuum=GAMMA**2/(2*FILLING*(1+GAMMA)**1.5))
    Path(__file__).with_name("order.json").write_text(json.dumps(data,indent=2)+"\n")
    for key in ["shear","static","gaussian_flat","cubic_one_loop"]:
        print(key,data[key][-1])

