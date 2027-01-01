"""Exact energy-record contrast on actual perfectly correctable 2D subcodes."""
from fractions import Fraction as F
from collections import defaultdict
import json,math,cmath
q=json.load(open('native_penalty.json'))
self10,self44=map(F,q['single_error_spectral_gram'])
e10,e44=map(F,q['native_3cycle_gaps'])
groups=defaultdict(list)
for a in q['channels']:groups[a['C']].append(a)
out=[]
for c,aa in groups.items():
 if len(aa)<2:continue
 assert len(aa)==2
 # D=g_a-g_b, norm^2=2(1-c/55), isometry on this subcode.
 norm=1-F(c,55)
 p=[(self10-F(a['G10']))/norm for a in aa]
 assert all(0<=x<=1 for x in p)
 assert all((self44-F(a['G44']))/norm==1-x for a,x in zip(aa,p))
 tv=abs(p[0]-p[1])
 time=math.pi/float(e44-e10)
 amps=[float(x)*cmath.exp(-1j*float(e10)*time)+float(1-x)*cmath.exp(-1j*float(e44)*time) for x in p]
 assert abs(abs(amps[0]-amps[1])-float(2*tv))<1e-12
 root=math.sqrt(float(p[0]*p[1]))+math.sqrt(float((1-p[0])*(1-p[1])))
 z=dict(C=c,subcode_dim=2,unweighted_cross_KL_Gram=str(F(c,55)),
  energy_outcome_gap_3_over_10_probabilities=list(map(str,p)),energy_environment_TV=str(tv),
  spectral_return_contrast_max=str(2*tv),relative_phase_pi_time_expression='110*pi/27',
  best_entanglement_fidelity_after_energy_outcome_leak=(1+root)/2,
  force_hessians=[a['native_cross_susceptibility'] for a in aa])
 out.append(z)
 print(z)
assert out[0]['C']==7 and out[0]['energy_environment_TV']=='1/72'
open('native_contrast.json','w').write(json.dumps(out,indent=2)+'\n')
