"""Autonomous flux selection does not itself supply the physical light excitation vacuum."""
from pathlib import Path
import json,itertools
import numpy as np
from scipy.linalg import block_diag
import sys
# Reuse actual previous signed flux and selected spinorial adjacency verbatim.
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'mass'))
from flux import matrix
from spin_lift import A
def H(f):
    D=np.eye(9)+3*np.sqrt(2)*matrix(f)
    Z=np.zeros_like(D)
    return np.block([[Z,D],[D.T,Z]])
def main():
    signs=[1,1,-1,1]
    spec=np.linalg.eigvalsh(block_diag(H(signs),-A))
    k=8;occ=spec[:k];empty=spec[k:]
    gap=empty[0]-occ[-1]
    print('spec',spec, 'gap8',gap)
    # Weyl: a bridge of operator norm t changes each eigenvalue by <=t,
    # hence the fixed-number Fermi excitation gap decreases by <=2t.
    bridge_max=.015
    assert gap-2*bridge_max>2
    light=np.sort(np.linalg.svd(np.eye(9)+3*np.sqrt(2)*matrix(signs),compute_uv=False))[:3]
    rows=[]
    for f in itertools.product((1,-1),repeat=4):
        a=np.linalg.eigvalsh(block_diag(H(f),-A))
        rows.append(dict(flux=list(f),filling8=float(a[:8].sum()),zero_chemical_energy=float(a[a<0].sum()),zero_chemical_filling=int((a<0).sum())))
    assert min(rows,key=lambda x:x['zero_chemical_energy'])['flux']==[1,1,1,1]
    assert min(rows,key=lambda x:x['filling8'])['flux'] in ([1,1,-1,1],[1,-1,1,1])
    out=dict(selected_flux=signs,selected_total=8,spectrum=spec.tolist(),light_chiral_singular_values=light.tolist(),highest_filled=float(occ[-1]),lowest_empty=float(empty[0]),physical_fixed_number_gap=float(gap),weak_bridge_norm_bound=bridge_max,weak_bridge_gap_lower=float(gap-2*bridge_max),zero_chemical_phase_test=rows,scope='Decoupled combined band with selected spin phase, static sign sectors; weak bridge Weyl certificate for fixed fields, not coupled quantum rotor spectral gap.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS zero-chemical vacuum vs autonomous phase selection obstruction')
if __name__=='__main__':main()
