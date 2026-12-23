"""Locate an off-slice modular target with two independent native BCC beams."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from threadpoolctl import threadpool_limits

from affine_packet import BOX, GRAD, RW, amplitude, spatial_operators


ROOT = Path(__file__).resolve().parents[1]
RADIUS = 1.
MODULAR_TIME = .45
TARGET = RADIUS*np.tanh(np.pi*MODULAR_TIME)
MOMENTUM = 28.


def predict(gradient):
    def theta(t): return gradient*(1-np.cos(t))
    def chart(t):
        rapidity = theta(t)
        T0 = quad(lambda s: np.cosh(theta(s)),0,t,epsabs=1e-13)[0]
        X0 = quad(lambda s: np.sinh(theta(s)),0,t,epsabs=1e-13)[0]
        x = -X0/np.cosh(rapidity)
        return T0+x*np.sinh(rapidity), x
    t = brentq(lambda time: chart(time)[0]-TARGET,0.,1.1,xtol=1e-14)
    return np.array([t, chart(t)[1]])


def run(grid, ticks, width=.15, wilson=RW):
    dx = BOX/grid
    dt = 2*np.pi/ticks
    x = dx*(np.arange(grid)-grid//2)
    k = 2*np.pi*np.fft.fftfreq(grid,dx)
    kinetic = np.sin(dx*k)/dx
    completion = wilson*2*np.sin(dx*k/2)**2/dx
    energy = np.hypot(kinetic,completion)
    rotation = .5*np.arctan2(kinetic,completion)
    spin = np.column_stack([np.cos(rotation),np.sin(rotation)])
    centers = np.array([-TARGET,TARGET])
    p = np.array([MOMENTUM,-MOMENTUM])
    envelopes = np.exp(-width**2*(k[:,None]-p)**2-1j*k[:,None]*(centers-x[0]))
    Fourier = spin[:,:,None]*envelopes[:,None,:]
    initial = np.fft.ifft(Fourier,axis=0)
    norms = np.sqrt((abs(initial)**2).sum(axis=(0,1)))
    Fourier /= norms
    def centroids(density):
        return x @ density / density.sum(axis=0)
    def flat_positions(t):
        field = np.fft.ifft(Fourier*np.exp(-1j*t*energy)[:,None,None],axis=0)
        return centroids((abs(field)**2).sum(axis=1))
    def gap(pos): return pos[1]-pos[0]
    flat_time = brentq(lambda t: gap(flat_positions(t)), 0.,1.1,xtol=1e-13)
    flat = np.array([flat_time,flat_positions(flat_time).mean()])
    state = (initial/norms).reshape(-1,2)
    h0,_ = spatial_operators(np.ones(grid),dx,wilson)
    h1,_ = spatial_operators(amplitude(x+dx/2,GRAD),dx,wilson)
    series = []
    worst_norm, outside = 0.,0.
    for tick in range(int(np.ceil(1.05/dt))):
        t = tick*dt
        if tick%4==0:
            density = (abs(state.reshape(grid,2,2))**2).sum(axis=1)
            pos = centroids(density)
            worst_norm = max(worst_norm, max(abs(density.sum(axis=0)-1)))
            outside = max(outside, max(density[abs(x)>.25/GRAD].sum(axis=0)))
            series.append([t,*pos])
            if len(series)>5 and gap(series[-3][1:])<0:
                break
        j = np.sin(t+dt/2)
        def step(v):
            return -1j*(h0@v + j*(h1@v))
        s1 = step(state)
        s2 = step(state+dt*s1/2)
        s3 = step(state+dt*s2/2)
        s4 = step(state+dt*s3)
        state += dt*(s1+2*s2+2*s3+s4)/6
    series = np.array(series)
    crossing = np.flatnonzero(series[:,2]-series[:,1]<0)[0]
    local = series[crossing-3:crossing+3]
    curves = CubicSpline(local[:,0], local[:,1:])
    curved_t = brentq(lambda t: gap(curves(t)), local[2,0],local[3,0],xtol=1e-13)
    affine = np.array([curved_t, curves(curved_t).mean()])
    predicted = predict(GRAD)
    shift = affine-flat
    target_shift = predicted-predict(0.)
    assert worst_norm < 2e-5
    return dict(grid=grid,spatial_spacing=dx,ticks_per_period=ticks,width=width,wilson=wilson,
                observed_flat_tx=flat.tolist(), observed_affine_tx=affine.tolist(),
                differential_tx=shift.tolist(), differential_errors_tx=(shift-target_shift).tolist(),
                relative_differential_errors_tx=(shift/target_shift-1).tolist(),
                max_norm_error=worst_norm,max_probability_outside_affine_slab=outside,
                measured_launch_centers=series[0,1:].tolist(),near_crossing=local.tolist())


def main():
    with threadpool_limits(limits=1):
        runs = []
        for n, ticks in [(800,1536),(1600,3072),(3200,6144),(6400,12288)]:
            result = run(n,ticks)
            runs.append(result)
            print(n,result["differential_tx"],result["relative_differential_errors_tx"],flush=True)
        controls = [run(1600,6144),run(3200,6144,width=.12),run(3200,6144,wilson=0)]
    data = dict(proper_radius_at_initial_slice=RADIUS,modular_parameter=MODULAR_TIME,
                minkowski_target_TX=[TARGET,0.],gradient=GRAD,momentum=MOMENTUM,
                analytic_flat_tx=predict(0.).tolist(),analytic_affine_tx=predict(GRAD).tolist(),
                predicted_differential_tx=(predict(GRAD)-predict(0.)).tolist(),
                runs=runs,controls=controls)
    (ROOT/"results"/"modular_event.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
