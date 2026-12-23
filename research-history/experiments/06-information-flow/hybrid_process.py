"""One specified classical record / quantum transmission process; no geometry inferred."""
from common6 import *
from information_flow import history_unitary
def run():
    # A classical register controls the collision rate; its value is copied into two output records.
    # Quantum branches are evaluated exactly, avoiding redundant classical tensor dimensions.
    plus=np.array([1,1])/np.sqrt(2);mem=np.outer(plus,plus)
    vac=np.diag([1.,0.]);rho0=kron(mem,vac,vac);branches=[]
    for label,theta in [(0,.25),(1,.55)]:
        u=history_unitary(theta,2);r=u@rho0@u.conj().T
        rm=partial_trace(r,[2,2,2],[0]);rf=partial_trace(r,[2,2,2],[1,2])
        # Decoder with all outputs reverses the unitary; separate output access is noisy.
        reversed_state=u.conj().T@r@u
        branches.append(dict(label=label,theta=theta,memory_coherence=float(2*abs(rm[0,1])),
            memory_excitation=float(rm[1,1].real),output_entropy=entropy(rf),
            global_decoding_error=trace_distance(reversed_state,rho0),
            conditional_record_error=0.))
    # The classical registers contain (c,c,c) with c uniform.
    joint=np.zeros((2,2,2));joint[0,0,0]=joint[1,1,1]=.5
    return dict(branches=branches,central_probabilities=[.5,.5],
         each_record_information=float(np.log(2)),classical_record_error=float(1-joint[0,0,0]-joint[1,1,1]),
         specified_clock='Collision count times an externally calibrated step; not universal proper time',
         scope='Classical control couples the record label to quantum transmission. Record interfaces and causal circuit order are supplied; no selected spacetime.')
if __name__=='__main__':save6('hybrid_process',run())
