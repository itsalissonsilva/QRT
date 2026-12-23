"""Ground-state and released-pulse readouts of a chain of paired quantum registers."""

import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, svd, toeplitz
from scipy.special import xlogy


def yield_nats(mixing):
    p = (1 + mixing) / 2
    return float(np.log(2) + xlogy(p, p) + xlogy(1-p, 1-p))


def mode_grid(length, field):
    k = np.pi * (2*np.arange(length)+1) / length
    energy = np.sqrt((field-1)**2 + 4*field*np.sin(k/2)**2)
    return k, energy


def uniform(length, field, separation=None):
    r = length//2 if separation is None else separation
    k, e = mode_grid(length, field)
    d = np.arange(1-r, r)[:, None]
    harmonics = ((np.cos(d*k) - field*np.cos((d+1)*k)) / e).mean(axis=1)
    matrix = toeplitz(harmonics[r-1:], harmonics[r-1::-1])
    visibility = float(np.linalg.det(matrix))
    mixing = np.mean((field-np.cos(k))/e)
    mixing_slope = np.mean(np.sin(k)**2/e**3)
    return dict(L=length, g=field, r=r, visibility=visibility,
                attempts_per_ebit=2/(1+visibility), bright_probability=(1+visibility)/2,
                transverse_mixing=float(mixing), local_yield=yield_nats(mixing),
                yield_slope=float(np.arctanh(mixing)*mixing_slope), pair_gap=float(4*e.min()))


def alternating(length, first, second, h):
    coupling = np.tile((first, second), length//2)
    a = h*np.eye(length)
    row = np.arange(length-1)
    a[row, row+1] = -coupling[:-1]
    a[-1,0] = coupling[-1]
    u, s, vh = svd(a, check_finite=False)
    polar = u @ vh
    r = length//2
    visibility = float(np.linalg.det(-polar[:r,1:r+1]))
    return dict(L=length, J_even=first, J_odd=second, h=h, visibility=visibility,
                pair_gap=float(4*s[-1]), mixing=float(np.trace(polar)/length))


def linear_kernel(length, field, time):
    k, e = mode_grid(length, field)
    k, e = k[:length//2], e[:length//2]
    return float((8/length)*np.sum((np.sin(k)/e)**2 * np.sin(4*e*time)))


def regional_frontier(psi, h, levels, basis, z, g, source):
    """Off-symmetry local pulses, native interval flux, and the frontier's second variation."""
    n, length = z.shape
    labels = np.arange(n)
    def pauli(state, site, letter):
        if letter == "Z":
            return z[:,site]*state
        if letter == "X":
            return state[labels^(1<<site)]
        return (1j*z[:,site]*state)[labels^(1<<site)]
    def word(state, factors):
        for site,letter in factors:
            state=pauli(state,site,letter)
        return state
    def pulse(s):
        state=psi.copy().astype(complex)
        for coeff,factors in source:
            state=np.cos(coeff*s)*state+1j*np.sin(coeff*s)*word(state,factors)
        return state
    def observe(state):
        xyz=np.array([[(state.conj()@pauli(state,j,p)).real for p in "XYZ"] for j in range(length)])
        b=abs(state)**2@(z*np.roll(z,-1,axis=1))
        left_current=np.array([-2*g*(state.conj()@word(state,[((j-1)%length,"Z"),(j,"Y")])).real
                               for j in range(length)])
        # Direct spectra of encoded physical dimer marginals and their individual endpoints.
        yields=[]
        for j in range(length):
            lower=labels[(labels&(1<<j))==0]
            mat=np.stack([state[lower],state[lower^(1<<j)]])
            rho=mat@mat.conj().T
            p=np.diag(rho).real
            spectrum=eigh(rho,eigvals_only=True)
            yields.append(-sum(xlogy(p,p))+sum(xlogy(spectrum,spectrum)))
        return np.column_stack([yields,2/(1+b),-b-g*xyz[:,0],left_current,xyz,b])
    baseline=observe(psi)
    x,b=baseline[0,4],baseline[0,-1]
    A=np.arctanh(x)
    K=(1+b)**2*A/(2*g)
    s=.0002
    signed=[basis.T@pulse(sign*s) for sign in (-1,1)]
    def at_time(t):
        return [observe(basis@(np.exp(-1j*t*levels)*vec)) for vec in signed]
    def variation(t):
        minus,plus=at_time(t)
        return (plus-minus)/(2*s)
    I=slice(1,4)
    response=[]
    for t in (.1,.45,1.1):
        v=variation(t)
        mismatch=v[:,0]-K*v[:,1]
        slope0=float(mismatch.sum())
        assert abs(slope0)<1.e-6
        regional=float(mismatch[I].sum())
        predicted=float(-A/g*v[I,2].sum())
        flux=float(A/g*(v[4,3]-v[1,3]))
        dt=.0005
        dv=(variation(t+dt)-variation(t-dt))/(2*dt)
        departure=float((dv[I,0]-K*dv[I,1]).sum())
        assert abs(regional-predicted)<1.e-6 and abs(flux-departure)<2e-5
        response.append(dict(t=t,net_yield=float(v[:,0].sum()),net_cost=float(v[:,1].sum()),
                             full_defect=slope0,interval_defect=regional,from_energy=predicted,
                             defect_derivative=departure,from_current=flux))
    assert max(abs(r["interval_defect"]) for r in response)>1e-2
    assert max(abs(r["from_current"]) for r in response)>1e-2
    minus,plus=at_time(0)
    first=(plus-minus)/(2*s)
    second=(plus+minus-2*baseline)/s**2
    dx,dy,dz,db=first[:,4:].T
    qy=dx**2/(1-x*x)+(A/x)*dy**2+(A/x-1)*dz**2
    qa=4*db**2/(1+b)**3
    measured=float(np.sum(second[:,0]-K*second[:,1]-(qy-K*qa)))
    tangent=sum(1j*coeff*word(psi,factors) for coeff,factors in source)
    projected=basis.T@tangent
    energy_curvature=float(2*np.sum((levels-levels[0])*abs(projected)**2))
    predicted=-A/g*energy_curvature
    assert predicted<0 and abs(predicted-measured) < 1e-4
    return dict(K=float(K),calibration_x=x,calibration_b=b,source=source,interval=[1,2,3],
                response=response,source_step=s,curvature=float(measured),spectral_prediction=float(predicted),
                energy_curvature=energy_curvature)


def spin_check(length, field):
    """Full logical-spin diagonalization, matrix interferometer, and exact post-kick density."""
    labels = np.arange(2**length)
    z = 1-2*((labels[:, None] >> np.arange(length)) & 1)
    zz = (z*np.roll(z,-1,axis=1)).sum(axis=1)
    mx = np.zeros((len(labels),len(labels)))
    for j in range(length):
        mx[labels, labels^(1<<j)] = 1
    h = -np.diag(zz)-field*mx
    levels, basis = eigh(h)
    psi = basis[:,0]
    mixing = float(psi@mx@psi/length)
    out = []
    for r in (1,2,length//2):
        bright = ((z[:,0]+z[:,r])/2)*psi
        dark = ((z[:,0]-z[:,r])/2)*psi
        actual = float(bright@bright)
        prediction = uniform(length,field,r)
        assert abs(actual+dark@dark-1) < 2e-14
        assert abs(actual-prediction["bright_probability"]) < 2e-14
        assert abs(mixing-prediction["transverse_mixing"]) < 2e-14
        out.append(dict(r=r, bright_probability=actual, visibility=2*actual-1))
    # Directly use the physical two-qubit density derived from the traced many-body vector.
    # In the code |00>, |11> only these two indices have support.
    def local_yield(state):
        marg = state.reshape(-1,2).T @ state.reshape(-1,2).conj()
        probs = np.diag(marg).real
        eig = np.maximum(0,eigh(marg,eigvals_only=True))
        return float(-np.sum(xlogy(probs,probs))+np.sum(xlogy(eig,eig)))
    y = local_yield(psi)
    assert abs(y-yield_nats(mixing)) < 1e-13
    delta = 1e-5
    drive_e, drive_u = eigh(mx)
    kicks = [basis.T @ (drive_u @ (np.exp(1j*s*delta*drive_e)*(drive_u.T@psi))) for s in (-1,1)]
    release = []
    for t in (.11,.4,.72,1.3,2.2):
        evolved = [basis@(np.exp(-1j*t*levels)*a) for a in kicks]
        direct = (local_yield(evolved[1])-local_yield(evolved[0]))/(2*delta)
        prediction = np.arctanh(mixing)*linear_kernel(length,field,t)
        assert abs(direct-prediction)<1e-8
        release.append(dict(time=t, fd_yield=direct, native_kernel=float(prediction)))
    drives=[[(.73,[(1,"Y"),(2,"Z")]),(-.39,[(5,"Y")]),(.21,[(6,"X")])],
            [(-.24,[(3,"Y"),(4,"Z")]),(.58,[(1,"X")]),(.37,[(2,"Y")])]]
    regional=[regional_frontier(psi,h,levels,basis,z,field,source) for source in drives]
    return dict(L=length,g=field,fringes=out,distillable_yield=y,post_kick=release,
                regional_frontiers=regional)


def main():
    fields = (.7,1.,1.3)
    sizes = (16,32,64,128,256,512)
    runs = [uniform(l,g) for g in fields for l in sizes if g!=1.3 or l<=128]
    ordered = [s for s in runs if s["g"]==.7]
    plateau = (1-.7**2)**.25
    assert abs(ordered[-1]["visibility"]-plateau) < 1.e-12
    critical = [s for s in runs if s["g"]==1]
    universal = []
    for a,b in zip(critical,critical[1:]):
        universal.append(dict(L=b["L"], fringe_exponent=float(np.log2(a["visibility"]/b["visibility"])),
                              gap_exponent=float(np.log2(a["pair_gap"]/b["pair_gap"])),
                              log_yield_coefficient=float((b["yield_slope"]-a["yield_slope"])/np.log(2))))
    prediction = np.arctanh(2/np.pi)/np.pi
    assert abs(universal[-1]["fringe_exponent"]-.25)<1.e-4
    assert abs(universal[-1]["log_yield_coefficient"]-prediction)<1.e-4
    # Fixed physical dimerization, same critical point but a separately predictable speed.
    alternate = [alternating(l,.5,2.,1.) for l in sizes[:-1]]
    for l in (16,32):
        eq = alternating(l,1.,1.,1.)
        rf = uniform(l,1.)
        assert abs(eq["visibility"]-rf["visibility"])<1e-12
    exponent = np.log2(alternate[-2]["visibility"]/alternate[-1]["visibility"])
    assert abs(exponent-.25)<.001
    exact_speed = 4*.5*2/(.5+2)
    assert abs(alternate[-1]["L"]*alternate[-1]["pair_gap"]/(2*np.pi)-exact_speed)<.001
    # Mean over one high-frequency edge period suppresses the oscillatory endpoint correction.
    k, e = mode_grid(65536,1.)
    k, e = k[:len(k)//2], e[:len(k)//2]
    weight = (8/65536)*(np.sin(k)/e)**2
    period = 2*np.pi/8
    memory = []
    for t in (8.,16.,32.,64.,128.,256.):
        raw = np.sum(weight*np.sin(4*e*t))
        smoothed = np.sum(weight*np.sin(4*e*t)*np.sinc(2*e*period/np.pi))
        memory.append(dict(time=t, raw_t_chi_y=float(t*np.arctanh(2/np.pi)*raw),
                           window_t_chi_y=float(t*np.arctanh(2/np.pi)*smoothed)))
    assert abs(memory[-1]["window_t_chi_y"]/prediction-1)<.002
    # Thermodynamic finite-temperature limit for the exactly commuting g=0 chain.
    temperatures = [dict(temperature=T, xi=-1/np.log(np.tanh(1/T))) for T in (.5,.75,1,1.5)]
    report = dict(units="J=hbar=a=1; yield in nats per independently supplied dimer",
                  uniform=runs, critical_scaling=universal, ordered_plateau=plateau,
                  critical_yield_log_coefficient=float(prediction),
                  alternating_critical=alternate, alternating_last_fringe_exponent=float(exponent),
                  alternating_critical_speed=exact_speed, critical_memory=memory,
                  g0_thermal_correlation_length=temperatures, spin_checks=[spin_check(8,g) for g in fields])
    Path(__file__).with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(dict(ordered=ordered[-1]["visibility"],critical=universal[-1],
                          alternating_critical=exponent,memory=memory[-1],yield_log=prediction),indent=2))


if __name__=="__main__":
    main()
