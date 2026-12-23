"""Reciprocal orbital scattering and the response to a released matter pair, hbar=1."""
import json
from pathlib import Path
from itertools import product
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp


ROOT = Path(__file__).resolve().parent
I = np.eye(3)
B = np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]])/np.sqrt(2)
R = np.concatenate(([I],2*B[:,:,None]*B[:,None,:]-I))
PAULI = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
GAMMA = np.array([np.kron(PAULI[0],p) for p in PAULI])
MASS = np.kron(PAULI[2],np.eye(2))
AXES = np.array([*I,(I[0]+I[1])/np.sqrt(2),(I[0]+I[2])/np.sqrt(2),(I[1]+I[2])/np.sqrt(2)])
G, LAM, GAP, M = 100., .001, 1., .020
LOCAL = GAP*(np.eye(7)-np.ones((7,7))/7)
MA,MB = np.triu_indices(3,1)


def vec(t):
    return np.r_[np.diag(t), np.sqrt(2)*t[MA,MB]]


def mat(v):
    result = np.diag(v[:3])
    result[MA,MB] = result[MB,MA] = v[3:]/np.sqrt(2)
    return result


def rows(dirs):
    return np.array([vec(np.outer(d,d)) for d in dirs])


def native_frame(pop):
    return I+LAM*np.einsum("a,aij->ij",pop,R)


def svec(k):
    return 2*G*np.sin(k@B.T)@B


def stationary(grid, filling):
    # Ground spin density for the native orbital Hamiltonian in the true occupied material.
    # 'filling' is a physical upper-band fraction, with the same holes in the lower band.
    pop = np.ones(7)/7
    for _ in range(100):
        frame = native_frame(pop)
        spin = grid@frame.T
        energy = np.sqrt((spin**2).sum(axis=1)+M*M)
        negative = (2*(2*filling-1)/energy)[:,None]*spin
        force_tensor = negative.T@grid/len(grid)
        force = np.einsum("aij,ij->a",R,force_tensor)
        energies, states = np.linalg.eigh(LOCAL+LAM*np.diag(force))
        next_pop = states[:,0]**2
        if np.max(abs(pop-next_pop))<1e-14:
            break
        pop = next_pop
    else:
        raise ArithmeticError("stationary iteration did not converge")
    return pop, energies, states


def source(unit, axis, omega, f):
    energy = omega/2
    radius = np.sqrt(energy**2-M**2)
    # Narrow incoming particle-hole shell in the local continuum band, Fs=p.
    direction, weight = unit
    p = radius*direction
    a = p/f
    pump = (a@axis)[:,None]*axis
    current = 2*(pump-p*np.sum(p*pump,axis=1)[:,None]/energy**2)
    # Unit shell-drive convention removes common radial and density factors.
    tensor = np.einsum("i,ij,ik->jk",weight,current,a)/(radius/f)**2
    stress = f*(tensor+tensor.T)/2
    forces = np.einsum("aij,ij->a",R,tensor)
    return stress, forces


def geometries(frame, f, wave):
    gain = np.linalg.norm(B@frame.T,axis=1)
    price = mat(np.linalg.solve(rows(B),(f/gain)**2))
    # Diagonalize the released material block rather than constructing the readout from prices.
    def band(k,m):
        a = frame@svec(k)
        h = np.tensordot(a,GAMMA,axes=1)+m*MASS
        en, states = np.linalg.eigh(h)
        u = states[:,-1]
        vspin = np.array([np.vdot(u,gm@u).real for gm in GAMMA])
        grad = 2*G*(B.T@(np.cos(B@k)[:,None]*B))@(frame.T@vspin)
        return en[-1], grad
    pole_dual = mat(np.linalg.solve(rows(B),[(band(wave*d,0)[0]/(4*G*f*wave))**2 for d in B]))
    clocks = []
    for m in (.81,1.31):
        velocities, times = [],[]
        for d in np.vstack([B,I,np.array([1,-2,3])/np.sqrt(14)]):
            k = wave*d
            e,v = band(k,m)
            velocities.append(v/(4*G*f))
            times.append((e-k@v)/m)
        tensor = np.linalg.lstsq(rows(velocities),1-np.array(times)**2,rcond=None)[0]
        clocks.append(mat(tensor))
    return price,np.linalg.inv(pole_dual),*clocks


def main():
    q = np.array(list(product(np.arange(-5,5)*np.pi*np.sqrt(2)/5,repeat=3)))
    grid = svec(q)
    pop, levels, eig = stationary(grid,np.zeros(len(grid)))
    frame = native_frame(pop)
    f = np.trace(frame)/3
    np.testing.assert_allclose(frame,f*I,atol=1e-13)
    gaps = levels[1:]-levels[0]
    weights = eig[:,[0]]*eig[:,1:]
    z,w=leggauss(12)
    az=np.arange(24)*2*np.pi/24
    zz,phi=np.meshgrid(z,az,indexing="ij")
    dirs=np.column_stack([np.sqrt(1-zz.ravel()**2)*np.cos(phi.ravel()),
                          np.sqrt(1-zz.ravel()**2)*np.sin(phi.ravel()), zz.ravel()])
    unit=(dirs,np.repeat(w/48,24))
    data=[]
    mode_checks=[]
    for omega in (.06,.12,.24):
        assert 2*M < omega < gaps.min()
        susceptibility=(weights*(-2*gaps/(gaps*gaps-omega**2)))@weights.T
        output=[]
        for axis in AXES:
            stress,force=source(unit,axis,omega,f)
            # The first factor lambda is the reciprocal force; the second is the hop readout.
            dpop_per_lambda=susceptibility@force
            df_per_lamsq=np.einsum("a,aij->ij",dpop_per_lambda,R)
            output.append((stress,dpop_per_lambda,df_per_lamsq))
        for name,coeff in [("isotropic",[1,1,1,0,0,0]),("diagonal1",[1,-1,0,0,0,0]),
                           ("diagonal2",[1,1,-2,0,0,0]),("xy",[-.5,-.5,0,1,0,0]),
                           ("xz",[-.5,0,-.5,0,1,0]),("yz",[0,-.5,-.5,0,0,1]),
                           ("mixed",[.4,-.3,.18,.7,-.49,.31])]:
            stress,dp,df = [np.tensordot(coeff,[record[k] for record in output],axes=1) for k in range(3)]
            h = -2*df/f
            tilt = [float((np.trace(h)-n@h@n)/2) for n in [B[2],B[3]]]
            mode_checks.append(dict(omega=omega,name=name,stress=stress.tolist(),per_lambda2_gram=h.tolist(),
                                    tilted_area_per_lambda2=tilt,
                                    molecular_yield_slope_per_lambda=float(-np.log(pop)@dp),
                                    source_contracts_price=float(np.sum(h*stress))))
        hcols = np.column_stack([vec(-2*r[2]/f) for r in output])
        tcols = np.column_stack([vec(r[0]) for r in output])
        transfer = hcols @ np.linalg.inv(tcols)
        eigenvalues=np.linalg.eigvalsh(transfer)
        assert eigenvalues[0]>0 and np.max(abs(transfer-transfer.T))<1e-11
        data.append(dict(omega=omega,source_rank=int(np.linalg.matrix_rank(tcols)),
                         gain_gram_per_lambda2_over_stress=eigenvalues.tolist(),
                         dpop_over_lambda=[r[1].tolist() for r in output]))
    price_clocks=[]
    selected=[np.array(r["per_lambda2_gram"]) for r in mode_checks if r["omega"]==.12]
    for wave in (.012,.006,.003,.0015):
        all_errors=[]
        for wanted in selected:
            df=-f*wanted/2
            # Numerical directional differentiation. The common rescaling by lambda^2
            # avoids cancellation and is undone on all reported physical source slopes.
            delta=1e-5
            rp=geometries(frame+delta*df,f,wave)
            rm=geometries(frame-delta*df,f,wave)
            deriv=[(p-m)/(2*delta) for p,m in zip(rp,rm)]
            all_errors.append([float(np.max(abs(x-wanted))) for x in deriv])
        price_clocks.append(dict(wave_number=wave, per_mode_errors=all_errors,
                                 maximum_by_instrument=np.max(all_errors,axis=0).tolist()))
    assert max(price_clocks[-1]["maximum_by_instrument"])<2e-4
    # Truly stationary post-loading comparison, reached by adiabatically loading real
    # particle-hole occupations and allowing the orbital to follow its gapped branch.
    unitgrid=grid/np.maximum(np.linalg.norm(grid,axis=1,keepdims=True),1e-9)
    loaded,_,_ = stationary(grid,.4*(unitgrid@AXES[4])**2)
    new_frame=native_frame(loaded)
    exact_pole=f*f*np.linalg.inv(new_frame.T@new_frame)
    lg=f*f/np.sum((B@new_frame.T)**2,axis=1)
    finite_diff=np.einsum("ai,ij,aj->a",B,exact_pole,B)-lg
    assert min(finite_diff)>-2e-14 and max(finite_diff)>1e-14
    # Time domain. A physical matter filter creates a real interband coherence at t=0,
    # then neither carrier nor orbital is driven. The contact responds with a retarded delay.
    freq=.12
    _,inc=source(unit,AXES[4],freq,f)
    drive=weights.T@inc
    def oscillator(t, yz):
        return np.r_[yz[6:],-gaps**2*yz[:6]-2*gaps*drive*np.cos(freq*t)]
    tarr=np.linspace(0,30,80)
    sol=solve_ivp(oscillator,[0,tarr[-1]],np.zeros(12),t_eval=tarr,rtol=1e-10,atol=1e-12)
    analytic=(-2*gaps*drive/(gaps*gaps-freq**2))[:,None]*(np.cos(freq*tarr)-np.cos(np.outer(gaps,tarr)))
    time_error=np.max(abs(weights@(sol.y[:6]-analytic)))
    assert time_error<1e-8
    result=dict(parameters=dict(g=G,lambda_strength=LAM,orbital_gap=GAP,matter_mass=M),
                vacuum_populations=pop.tolist(),vacuum_frame_scale=f, excitation_gaps=gaps.tolist(),
                sources=data,modes=mode_checks,geometry=price_clocks,
                stationary_loaded_pop=loaded.tolist(),stationary_pole_minus_price_squared=finite_diff.tolist(),
                time_response=dict(omega=freq,maximum_population_response_per_lambda=float(np.max(abs(weights@analytic))),
                                   numerical_time_error=float(time_error)))
    (ROOT/"orbital.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("p / gaps",pop,gaps)
    print("dynamic gains",[(r["omega"],r["gain_gram_per_lambda2_over_stress"]) for r in data])
    print("geometry",price_clocks[-1]["maximum_by_instrument"],"finite",finite_diff,"time",time_error)


if __name__=="__main__":
    main()
