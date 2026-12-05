from pathlib import Path
import sys,json
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'two_port_pascal_interface'
sys.path.insert(0,str(base))
from orbit_activation import table
V,O,A,B=table()
cols=[tuple(r for r,row in enumerate(A) if row>>i&1) for i in range(len(V[3]))]
assert all(len(s)==7 for s in cols) and len(set(cols))==len(cols)
sig={(z,s) for z in (1,2) for s in cols+[(r,) for r in range(len(A))]}
assert len(sig)==2*(len(cols)+len(A))
print(json.dumps(dict(memory_sites=len(cols),check_compensators=len(A),distinct_single_phase_fault_signatures=len(sig),memory_signature_weight=7,compensator_signature_weight=1),indent=2))
