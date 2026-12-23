"""Leading commutator-expansion optics of a straight real Moyal brane, in NC units."""
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
packet_library = HERE.parent.parent / "QRT_interacting_vacuum_pulse_test" / "pulses"
sys.path.insert(0, str(packet_library))
from packets import METRIC, PHASES, nodes, sources, transitions, wedge_slice


THETA = np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                  [0., 0., 0., 1.], [0., 0., -1., 0.]])
G_EMBED = np.diag([-1., 1., -1., -1.])
SPATIAL = np.eye(4)[1:]
E_UNIT = 1/32
ENERGY = 1.e-4*E_UNIT


def kinetic(t, metric):
    return t @ metric @ np.swapaxes(t, -1, -2)


def field_strength(p, a):
    return p[..., :, None]*a[..., None, :] - a[..., :, None]*p[..., None, :]


def brane_lagrangian(f):
    inverse = np.linalg.inv(THETA)+f
    t = np.linalg.inv(inverse)
    rho = np.sqrt(np.linalg.det(inverse))
    return -rho*np.einsum("ij,kl,ik,jl->", t,t,G_EMBED,G_EMBED)/4


def operators(momentum):
    p = momentum @ METRIC
    f = field_strength(p[:, None, :], SPATIAL)
    dt = -THETA @ f @ THETA
    term = dt @ G_EMBED @ THETA.T
    dgamma = term + term.swapaxes(-1,-2)
    drho = np.trace(THETA @ f, axis1=-2, axis2=-1)/2
    density_vertex = dgamma + drho[:, :, None, None]*METRIC
    s = np.sum(p*momentum, axis=1)
    # The second variation of the matrix commutator action in temporal gauge.
    hessian = s[:, None, None]*np.eye(3)+p[:, 1:, None]*p[:, None, 1:]
    return dgamma, density_vertex, hessian


def kinetic_changes(momentum, q):
    dgamma, vertex, hessian = operators(momentum)
    source = np.einsum("naij,nij->na", vertex,q)/2
    gauge = np.linalg.solve(hessian, -source[..., None])[..., 0]
    induced = np.einsum("na,naij->nij", gauge, dgamma)
    direct = -kinetic(THETA, q)
    f = field_strength(momentum @ METRIC,np.c_[np.zeros(len(q)),gauge])
    return induced, direct, f


def probe_area(momentum, q, f, n, mass=.05, launch=.36):
    """Recover the area from the linearized massive matrix wave equation's sidebands."""
    # Complex step differentiates the full nonlinear coefficient at zero amplitude.
    # Use transpose, with no conjugation, in its analytic continuation.
    h = 1.e-6
    inverse = np.linalg.inv(THETA) + 1j*h*f
    t = np.linalg.inv(inverse)
    rho = np.sqrt(np.linalg.det(inverse))
    metric = G_EMBED - 1j*h*q
    wave_operator = rho[:,None,None]*kinetic(t,metric)
    p = momentum @ METRIC
    def average_sidebands(spatial):
        inc = np.r_[np.hypot(mass,np.linalg.norm(spatial)), -spatial]
        # Dividing out the external driven-field pole gives the amputated signal.
        measured = []
        for side in (-1,1):
            outgoing = inc + side*p
            transfer = np.einsum("ni,nij,j->n",outgoing,wave_operator,inc)-mass**2*rho
            measured.append(transfer.imag.sum()/h)
        return sum(measured)/2
    lapse = average_sidebands(np.zeros(3))/mass**2
    tangent = np.cross(n, np.eye(3)[np.argmin(abs(n))])
    tangent /= np.linalg.norm(tangent)
    energy2 = mass**2+launch**2
    area = 0.
    for axis in (tangent,np.cross(n,tangent)):
        symmetric = (average_sidebands(launch*axis)+average_sidebands(-launch*axis))/2
        area += (symmetric-energy2*lapse)/(2*launch**2)
    return area


def exact_input_checks():
    assert np.allclose(kinetic(THETA, G_EMBED), METRIC)
    p = np.array([[1., .05, -.09, .07], [1.3, -.2, .03, .08]])
    amplitude = np.array([.32, -.51, .26])
    dgamma, _, hessian = operators(p)
    errors = []
    for i,m in enumerate(p):
        f = field_strength(m @ METRIC,np.r_[0.,amplitude])
        step = 1.e-3
        second = (brane_lagrangian(f*step)+brane_lagrangian(-f*step)
                  -2*brane_lagrangian(0*f))/step**2
        reference = amplitude @ hessian[i] @ amplitude
        errors.append(abs(second/reference-1))
        plus = np.linalg.inv(np.linalg.inv(THETA)+1.e-5*f)
        minus = np.linalg.inv(np.linalg.inv(THETA)-1.e-5*f)
        measured = (kinetic(plus,G_EMBED)-kinetic(minus,G_EMBED))/(2.e-5)
        expected = np.einsum("a,aij->ij",amplitude,dgamma[i])
        assert np.allclose(measured,expected,rtol=1.e-7,atol=1.e-8)
    assert max(errors)<1.e-6
    return errors


def shell_transfer(omega):
    p = np.array([[omega,0.,0.,0.]])
    x,y,z = np.eye(3)
    basis = [np.outer(u,u) for u in (x,y,z)]
    basis += [(np.outer(a,b)+np.outer(b,a))/np.sqrt(2) for a,b in ((x,y),(x,z),(y,z))]
    maps = {k:[] for k in ("induced","direct","total")}
    for stress in basis:
        # Inverse of the minimally coupled massless scalar stress map in 4D,
        # with longitudinal components T_0a=0 by conservation at timelike rest.
        tensor = np.zeros((4,4))
        tensor[1:,1:] = stress
        q = tensor - .5*METRIC*np.trace(METRIC @ tensor)
        induced, direct, _ = kinetic_changes(p,q[None])
        for name, change in (("induced",induced),("direct",direct),("total",induced+direct)):
            # Covariant positive spatial strain equals delta gamma^ij in this rest frame.
            maps[name].append([float(np.sum(b*change[0,1:,1:])) for b in basis])
    return {n:np.array(v).T for n,v in maps.items()}


def main():
    errors = exact_input_checks()
    directions = np.eye(3).tolist()
    directions += [((a+b)/np.sqrt(2)).tolist() for a,b in
                   ((np.eye(3)[0],np.eye(3)[1]),(np.eye(3)[0],np.eye(3)[2]),(np.eye(3)[1],np.eye(3)[2]))]
    tensor_sources = sources()
    tensor_sources["yz_shear"] = tensor_sources["yz_plus"]-(tensor_sources["y"]+tensor_sources["z"])/2
    cases = []
    shell = []
    for center in (2.6,3.2,3.6):
        g = nodes(center*E_UNIT, width=.24*E_UNIT,spatial_width=.24*E_UNIT,
                  mass=0.,orders=(32,16,4,8))
        transfer = shell_transfer(center*E_UNIT)
        shell.append(dict(center_in_band_units=center,basis="xx,yy,zz,sqrt2 xy,sqrt2 xz,sqrt2 yz",
                          matrices={n:m.tolist() for n,m in transfer.items()},
                          ranks={n:int(np.linalg.matrix_rank(m,tol=1.e-10)) for n,m in transfer.items()}))
        for name, b in tensor_sources.items():
            full = transitions(g,b)
            eps = np.sqrt(ENERGY/(full.energy-ENERGY))
            factor = 2*eps/(1+eps**2)
            for i,n in enumerate(directions):
                n = np.array(n)
                plane,w = wedge_slice(g,b,n,full)
                induced, direct, f = kinetic_changes(plane.P,w.Q)
                # Full-plane aperture projects P_perp=0. The integrated divergence of
                # neighboring-ray displacements vanishes for this normalizable packet.
                screen = np.eye(3)-np.outer(n,n)
                gauge_area, contact_area = [np.einsum("ij,nij->",screen,t[:,1:,1:])/2
                                            for t in (induced,direct)]
                optical = probe_area(plane.P,w.Q,f,n)
                scale = np.sum(abs(induced))+np.sum(abs(direct))
                assert abs(optical-gauge_area-contact_area)<2.e-13*scale
                k = np.r_[1.,n]
                D = plane.P @ METRIC @ k
                stress = np.einsum("i,nij,j->n",k,w.T,k)
                for phase in PHASES:
                    real = factor*np.cos(phase)
                    c = real*2*np.pi*np.sum(stress/D**2)
                    d = real*optical
                    cases.append(dict(band=center,source=name,ray=i,phase=phase,
                                      energy=eps**2*full.energy/(1+eps**2),
                                      half_flux=factor*np.sin(phase)*np.sum(stress/D),
                                      affine_moment=-c/(2*np.pi),boost_target=c,
                                      collective_area=real*gauge_area,direct_area=real*contact_area,
                                      area=d,metric_area=real*(gauge_area+contact_area)))
    assert all(np.array_equal(s["ranks"]["induced"],3) for s in shell)
    for item in shell[1:]:
        np.testing.assert_allclose(item["matrices"]["total"],shell[0]["matrices"]["total"],atol=1e-12)
    witness=[]
    for center in (2.6,3.2,3.6):
        pair=[r for r in cases if (r["band"],r["source"],r["ray"])==(center,"yz_shear",5)]
        a,b=pair
        assert np.isclose(a["energy"]/ENERGY,1) and np.isclose(a["half_flux"]/b["half_flux"],1)
        assert np.isclose(a["area"]/b["area"],-1) and a["boost_target"]*a["area"]<0
        witness.append(dict(band=center,diagnostic_ratio=a["boost_target"]/a["area"],
                            **{k:a[k] for k in ("boost_target","area","half_flux","affine_moment","collective_area","direct_area")}))
    result=dict(scope="Tree-level long-wave Moyal brane, massless normal scalar; formal reference boost",
                nc_units=True,pulse_frequency_unit=E_UNIT,excitation_energy=ENERGY,
                probe_mass=.05,probe_momentum=.36,
                finite_difference_errors=errors,shell_transfer=shell,yz_shear=witness,cases=cases)
    (HERE/"brane.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(shell[0]["ranks"],np.array(shell[0]["matrices"]["total"]))
    print("yz shear:",witness)


if __name__ == "__main__":
    main()
