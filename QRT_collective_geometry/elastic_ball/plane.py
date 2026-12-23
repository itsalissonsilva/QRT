"""Flat, independently calibrated thick-slab reference for the elastic ball collar."""
import importlib.util
import json
from pathlib import Path
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
source = HERE.parents[1]/'QRT_stationary_relationship_scaling'/'elastic'/'slabs.py'
spec = importlib.util.spec_from_file_location('native_elastic_slabs',source)
slabs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(slabs)


def main():
    rows=[]
    with threadpool_limits(limits=1):
        for gap in (1,2):
            for aspect in (4,8,16,32):
                row=slabs.record(gap,0.,slabs.SPRINGS[0],aspect=aspect,period=256,orders=(5,22,10))
                rows.append(row)
                print(gap,aspect,row['material_quantum_density'],flush=True)
                (HERE/'plane.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
