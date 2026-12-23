"""Equal-energy pulse measurements at finite timelike transfer on the collective saddle."""
import json
import os
from pathlib import Path
import sys

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from collective_loop import BASIS, MASS, SPECIES, solve_exchange, stress_matrix, tagged_screen
from composite.bubble import curvature_coefficient, kernel

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/"QRT_interacting_vacuum_pulse_test"/"pulses"))
from packets import PHASES, half_ray, matched_epsilon, nodes, sources, transitions, wedge_slice

X,Y,Z = np.eye(3)
RAYS = dict(x=X,y=Y,z=Z,xy_plus=(X+Y)/np.sqrt(2),xz_plus=(X+Z)/np.sqrt(2),
            yz_plus=(Y+Z)/np.sqrt(2),xz_minus=(X-Z)/np.sqrt(2))
ROTATIONS = list(RAYS)[:6]
LAUNCHES = (.55,2.,5.)


def screen_frame(n,grid):
    a = np.cross(n,np.eye(3)[np.argmin(abs(n))])
    a /= np.linalg.norm(a)
    b = np.cross(n,a)
    q = grid.P[:,1:]@n
    frame = np.zeros((len(q),3,4))
    frame[:,0,1:],frame[:,1,1:] = a,b
    frame[:,2,0] = q/grid.omega
    frame[:,2,1:] = grid.P[:,:1]*n/grid.omega[:,None]
    return frame,q


def measure(center):
    grid = nodes(center)
    band = []
    stress_columns = []
    for source,B in sources().items():
        state = transitions(grid,B)
        amplitude = matched_epsilon(state.energy)
        energy = state.energy*amplitude**2/(1+amplitude**2)
        assert abs(energy/1e-4-1)<1e-13
        weight = amplitude/(1+amplitude**2)
        stress_columns.append(2*weight*np.cos(PHASES[0])*state.T.sum(0)[1:,1:])
        for ray,n in RAYS.items():
            g,w = wedge_slice(grid,B,n,state)
            frame,q = screen_frame(n,g)
            t = np.einsum("nai,nij,nbj->nab",frame,w.T,frame)
            exchange = solve_exchange(g.omega,t)
            projected = (exchange[:,0]+exchange[:,1])/2
            # Two independent deterministic checks: tensor optics and the response on each
            # irreducible channel computed from the vacuum curvature form factors.
            u2,u0 = kernel(g.omega**2)
            b = curvature_coefficient()
            scalar = np.trace(t,axis1=1,axis2=2)/3
            transverse = (t[:,0,0]+t[:,1,1])/2
            nonlocal_check = (-u2*(transverse-scalar)+u0*scalar/2)/(b*g.omega**2)
            scale = np.sum(np.abs(t))/(b*center**2)
            assert np.sum(abs(projected-nonlocal_check)) < 1e-11*scale
            for launch in LAUNCHES:
                readout = tagged_screen(exchange,g.omega,q,launch)
                assert np.sum(abs(readout-projected)) < 1e-12*scale
                cases = []
                for phase in PHASES:
                    flux,moment = weight*half_ray(w,g,n,phase)
                    area = 2*weight*np.cos(phase)*readout.sum()
                    cases.append(dict(phase=float(phase),half_flux=flux,affine_moment=moment,
                                      c=-2*np.pi*moment,area=area))
                band.append(dict(source=source,ray=ray,launch_k_over_M=launch,
                                 energy=energy,admixture=amplitude,signals=cases))
    singular = np.linalg.svd(np.array(stress_columns[:6]).reshape(6,9),compute_uv=False)
    return dict(center=center,source_singular_values=singular.tolist(),records=band)


def analyze(band,collar,cone):
    rows = {(r["source"],r["ray"]):r for r in band["records"] if r["launch_k_over_M"]==.55}
    c = np.array([[rows[src,ray]["signals"][0]["c"] for ray in ROTATIONS] for src in ROTATIONS])
    d = np.array([[rows[src,ray]["signals"][0]["area"] for ray in ROTATIONS] for src in ROTATIONS])
    singular = np.linalg.svd(d,compute_uv=False)
    assert singular[-1]/singular[0]>1e-4 and (c*d>0).all()
    assert band["source_singular_values"][-1]/band["source_singular_values"][0]>1e-4
    checks = {}
    for name,ray in (("xz_shear","xz_plus"),("trace","z")):
        a,rev = rows[name,ray]["signals"]
        assert np.isclose(a["half_flux"],rev["half_flux"],atol=0,rtol=1e-13)
        assert np.isclose(a["affine_moment"],-rev["affine_moment"],atol=0,rtol=1e-13)
        assert np.isclose(a["area"],-rev["area"],atol=0,rtol=1e-13)
        checks[name] = dict(**a,prediction_collar=a["c"]/collar,prediction_cone=a["c"]/cone,
                            ratio_collar=collar*a["area"]/a["c"],ratio_cone=cone*a["area"]/a["c"])
    all_c = np.array([s["c"] for row in rows.values() for s in row["signals"]])
    all_d = np.array([s["area"] for row in rows.values() for s in row["signals"]])
    return dict(center=band["center"],optical_singular_values=singular.tolist(),
                basis_signs_matching=int((c*d>0).sum()),checks=checks,
                trace_to_shear_required_eta=checks["xz_shear"]["ratio_cone"]/checks["trace"]["ratio_cone"],
                basis_relative_error_cone=np.linalg.norm(cone*d-c)/np.linalg.norm(c),
                all_sources_relative_error_cone=np.linalg.norm(cone*all_d-all_c)/np.linalg.norm(all_c),
                basis_relative_error_collar=np.linalg.norm(collar*d-c)/np.linalg.norm(c))


def main():
    bands = [measure(f) for f in (2.6,3.2,3.6)]
    # Open the entropy record only after every optical readout has been generated.
    vac = json.loads((ROOT/"entropy/vacuum.json").read_text(encoding="utf-8"))
    assert vac["bath_count"]==SPECIES and vac["bath_mass"]==MASS
    collar,cone = [vac[k] for k in ("eta_collar_leading_N","eta_cone_leading_N")]
    summary = [analyze(b,collar,cone) for b in bands]
    soft = []
    for freq in (.5,.125,.03125):
        eig = np.linalg.eigvalsh(stress_matrix(freq**2))
        soft.append(dict(omega=freq,spin2_chi_times_s=-2*freq**2/eig[-1],
                         trace_chi_times_s=-2*freq**2/eig[0]))
    output = dict(scope="Gauge-fixed tagged-matter boost and tagged probe; leading 1/N.",
                  bath_count=SPECIES,eta_collar=collar,eta_cone=cone,energy=1e-4,
                  infrared_kernel=soft,summary=summary,bands=bands)
    (ROOT/"pulses.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for row in summary:
        print(row["center"],row["checks"]["xz_shear"],row["basis_relative_error_cone"],flush=True)


if __name__=="__main__":
    main()
