"""Check the conformal embedding, the two independent lapses, and the ball's causal collar."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]


def check_slice(slope, radius):
    """Compare the pulled-back vacuum generator to the geodesic Dirichlet solution."""
    center = 2*np.sinh(slope*radius/2)**2 / slope
    radius_flat = np.sinh(slope*radius) / slope
    grid = np.linspace(-1, 1, 15)
    vectors = np.array(np.meshgrid(grid, grid, grid)).reshape(3, -1).T
    norm2 = np.sum(vectors**2, axis=1)
    x = radius_flat*vectors[norm2<1]
    x[:, 0] += center
    j = 1 + slope*x[:, 0]
    flat_weight = (radius_flat**2 - np.sum((x - [center,0,0])**2,axis=1))/(2*radius_flat)
    w_mod = flat_weight/j
    cosh_distance = 1 + slope**2*np.sum(x*x, axis=1)/(2*j)
    w_geo = (np.cosh(slope*radius)-cosh_distance)/(slope*np.sinh(slope*radius))

    # Differentiate the *modular* formula exactly in Cartesian coordinates,
    # then evaluate the geometric adjoint including its trace and Ricci terms.
    grad_flat = -(x - [center,0,0])/radius_flat
    unit = np.array([slope,0.,0.])
    eye = np.eye(3)
    tensor_errors = []
    lam = 2*slope/np.tanh(slope*radius)
    for s,w,dw in zip(j,flat_weight,grad_flat):
        h = eye/s**2
        grad = dw/s - w*unit/s**2
        second = -eye/(s*radius_flat) - (np.outer(unit,dw)+np.outer(dw,unit))/s**2 + 2*w*np.outer(unit,unit)/s**3
        hessian = second + (np.outer(grad,unit)+np.outer(unit,grad)-eye*(grad@unit))/s
        laplacian = s*s*np.trace(hessian)
        adjoint = hessian - laplacian*h + 2*slope**2*(w/s)*h
        tensor_errors.append(np.linalg.norm(adjoint-lam*h)/np.linalg.norm(lam*h))
    return dict(slope=slope, proper_radius=radius, euclidean_center=center, euclidean_radius=radius_flat,
                sample_points=len(x), max_lapse_difference=float(max(abs(w_mod-w_geo))),
                max_relative_tensor_residual=float(max(tensor_errors)), eigenvalue=lam)


def main():
    slope = lambda t: .12*np.sin(t)
    # X(t,x)=Z(t)+x e(t), dZ/dt=u, de/dt=b u, du/dt=b e.
    def derivatives(t, state):
        rapidity = state[0]
        return [slope(t), np.cosh(rapidity), np.sinh(rapidity)]
    sol = solve_ivp(derivatives, (0, 2.1), [0,0,0], dense_output=True, rtol=2e-13, atol=2e-14)
    def embed(t, x):
        theta, time, space = sol.sol(t)
        return np.array([time+x*np.sinh(theta), space+x*np.cosh(theta)])
    eta = np.diag([-1.,1.])
    metric_errors = []
    for t in np.linspace(.1,2.,9):
        for x in np.linspace(-1.25,1.25,11):
            ds = 1e-5
            jac = np.column_stack(((embed(t+ds,x)-embed(t-ds,x))/(2*ds),
                                   (embed(t,x+ds)-embed(t,x-ds))/(2*ds)))
            direct = jac.T@eta@jac
            metric_errors.append(np.max(abs(direct-np.diag([-(1+slope(t)*x)**2,1.]))))
    slices = [check_slice(.12,1.),check_slice(slope(np.pi/3),.5),check_slice(-.12,1.)]
    late = slices[1]
    initial_collar = abs(late["euclidean_center"]) + late["euclidean_radius"] + 1.25*np.pi/3
    output = dict(max_embedding_error=float(max(metric_errors)), slices=slices,
                  evolved_ball_max_initial_abs_x=initial_collar, affine_slab_half_width=.25/.12)
    assert initial_collar < output["affine_slab_half_width"]
    assert output["max_embedding_error"] < 1e-8
    assert max(row["max_relative_tensor_residual"] for row in slices) < 1e-12
    dest = ROOT/"results"/"affine_geometry.json"
    dest.write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(output,indent=2))


if __name__ == "__main__":
    main()
