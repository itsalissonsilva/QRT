"""Static response of the selected half-filled sign-flux band, per material site."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from dirac import FluxCube, frames


def susceptibilities(length, transfer):
    coordinates = (np.arange(length) + .5) * 2*np.pi/length
    k = 2*np.pi*np.array(transfer)/length
    cy = np.cos(coordinates)[:,None]
    cz = np.cos(coordinates)[None,:]
    dy = np.cos(coordinates + k[1])[:,None]
    dz = np.cos(coordinates + k[2])[None,:]
    result = np.zeros(3)
    for x in coordinates:
        cx, dx = np.cos(x), np.cos(x + k[0])
        norm1 = np.sqrt(cx**2 + cy**2 + cz**2)
        norm2 = np.sqrt(dx**2 + dy**2 + dz**2)
        coherence = (1 - (cx*dx+cy*dy+cz*dz)/(norm1*norm2))/2
        kernel = coherence/(2*(norm1+norm2))
        energy_vertex = norm2-norm1
        result += [kernel.sum(), (kernel*energy_vertex).sum(), (kernel*energy_vertex**2).sum()]
    result /= length**3
    return result


def matrix_check():
    cube = FluxCube(8)
    n = cube.L**3
    h = np.stack([cube.hopping(x).ravel() for x in np.eye(n).reshape((-1,)+(cube.L,)*3)],axis=1)
    values, basis = eigh(h)
    occupied = values < 0
    phase = np.exp(2j*np.pi*cube.xyz[0].ravel()/cube.L)
    entries = basis[:,~occupied].conj().T @ (phase[:,None]*basis[:,occupied])
    weights = 2*abs(entries)**2/(values[~occupied,None]-values[None,occupied])/n
    mean_energy = (values[~occupied,None]+values[None,occupied])/2
    actual = np.array([weights.sum(),(weights*mean_energy).sum(),(weights*mean_energy**2).sum()])
    predicted = susceptibilities(8,[1,0,0])
    if not np.allclose(actual,predicted,atol=3e-13):
        raise ValueError((actual,predicted))
    return dict(dense=actual.tolist(),momentum=predicted.tolist())


def run():
    fr=frames()
    p=np.mean(fr["pa"])
    rod_per_charge=-(fr["pa"][1]-fr["pa"][0])/(2-p)
    rows=[]
    for axis in ([1,0,0],[0,1,0],[1,1,0]):
        for multiple in (1,2,4,8,16):
            transfer=[multiple*i for i in axis]
            k=2*np.pi*np.linalg.norm(transfer)/128
            nn,ne,ee=susceptibilities(128,transfer)
            rows.append(dict(transfer=transfer,k_norm=k,number_number=nn,number_energy=ne,
                             energy_energy=ee,j_per_density_source=-rod_per_charge*nn,
                             residue_from_energy_source=-k*k*rod_per_charge*ne/ee))
    return dict(length=128,energy_unit="t J",rod_per_occupation=rod_per_charge,
                independent_matrix_check=matrix_check(),rows=rows)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    with threadpool_limits(limits=1):
        data=run()
    output=json.dumps(data,indent=2,allow_nan=False)
    if parser.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(output+"\n",encoding="utf-8")
    print(output)
