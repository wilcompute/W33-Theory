"""Energy-conserving odd qutrit memory comb with reusable number-state blanks."""
import numpy as np,json,itertools as it
def Uperm(basis,assign):
    idx={x:i for i,x in enumerate(basis)}; dst=set(assign.values()); assert len(dst)==len(assign)
    mapping=dict(assign)
    for E in sorted(set(map(sum,basis))):
        src=[b for b in basis if sum(b)==E and b not in mapping]
        rem=[b for b in basis if sum(b)==E and b not in dst]
        assert len(src)==len(rem)
        mapping.update(zip(src,rem))
    assert len(mapping)==len(basis) and len(set(mapping.values()))==len(basis)
    U=np.zeros((len(basis),len(basis)),int)
    for x,y in mapping.items():
        assert sum(x)==sum(y);U[idx[y],idx[x]]=1
    return U,mapping

# system energy 0,1,2; parity +,-,+. M blank at number 1.
b2=list(it.product(range(3),repeat=2))
pairs=[((0,1),(1,0)),((2,1),(1,2)),((1,1),(0,2))]
assign=dict(pairs+[(y,x) for x,y in pairs])
U1,mp1=Uperm(b2,assign); assert np.array_equal(U1@U1,np.eye(9))
# A blank at number1. output environment M,A, e=(m',a').
# Input (s,m,1) -> (s',m',a') parity flips, same sum;
# uninterrupted V1 images map back original s and M,A blank.
dest={
 (0,0):(1,0,0), (0,1):(1,0,1), (0,2):(1,1,1),
 (2,0):(1,0,2), (2,1):(1,1,2), (2,2):(1,2,2),
 (1,0):(0,1,1), (1,1):(0,1,2), (1,2):(2,1,1),
}
b3=list(it.product(range(3),repeat=3)); U2,mp2=Uperm(b3,{(s,m,1):y for (s,m),y in dest.items()})
assert np.array_equal(U2.T@U2,np.eye(27));assert all((s==1)!=(y[0]==1) for (s,m),y in dest.items())
Uf=np.kron(U1,np.eye(3,dtype=int))
# Clock is a degenerate bit. One autonomous permutation tick alternates U1 and U2.
O=np.zeros((27,27),int); W=np.block([[O,U2],[Uf,O]])
E=np.diag([sum(x) for x in b3]*2)
assert np.array_equal(W.T@W,np.eye(54)) and np.all(W@E==E@W)
init=[b3.index((i,1,1)) for i in range(3)];P=np.eye(54,dtype=int)[:,init]
assert np.array_equal(W@W@P,P)
# The blank/active memory level itself can select the stage: merge the two actions
# into ONE energy-preserving permutation, no extra clock register.
one_assign={(s,1,1):(*mp1[(s,1)],1) for s in range(3)}
one_assign.update({(s,m,1):y for (s,m),y in dest.items() if m!=1})
Uauto,auto_map=Uperm(b3,one_assign); Eauto=np.diag([sum(x) for x in b3]);Pa=np.eye(27,dtype=int)[:,init]
assert np.array_equal(Uauto.T@Uauto,np.eye(27)) and np.array_equal(Uauto@Eauto,Eauto@Uauto)
assert np.array_equal(Uauto@Uauto@Pa,Pa)
assert all((x[0]==1)!=(y[0]==1) for x,y in one_assign.items())
# Actual odd-causal comb with M active levels 0,2, fresh A=1. Environment has energies, no postselection.
V1=np.zeros((3,3,3));V2=np.zeros((3,9,3,3))
for i in range(3):
    s,m=mp1[(i,1)];V1[s,m,i]=1
for (s,m),(out,a,b) in dest.items():V2[out,3*a+b,s,m]=1
assert np.array_equal(V1.reshape(9,3).T@V1.reshape(9,3),np.eye(3))
assert np.array_equal(V2.reshape(27,9).T@V2.reshape(27,9),np.eye(9))
K=np.einsum('ami,bejm->eaibj',V1,V2).reshape(9,81); J=K.T@K/9
J1=V1.transpose(1,0,2).reshape(3,9);J1=J1.T@J1/3
red=np.trace(J.reshape(9,3,3,9,3,3),axis1=1,axis2=4).reshape(27,27); assert np.allclose(red,np.kron(J1,np.eye(3))/3)
P3=np.diag([1,-1,1]);support=np.kron(np.diag(np.kron(P3,P3))==-1,np.diag(np.kron(P3,P3))==-1);assert np.max(abs(J[~support,:]))==0
def channel(As):
 return [np.einsum('bejm,ja,ami->bei',V2,A,V1)[:,e,:] for A in As for e in range(9)]
def fidelity(ks):return sum(abs(np.trace(k))**2/9 for k in ks)
I=np.eye(3)
ks=channel([I]);assert abs(fidelity(ks)-1)<1e-15
d=channel([(I+P3)/2,(I-P3)/2]);assert abs(fidelity(d)-5/9)<1e-15
r=channel([np.outer(I[:,1],I[:,i]) for i in range(3)]);assert abs(fidelity(r)-4/9)<1e-15
# Minimal energy-support count for sampled nondegenerate integer spectra:
cases=[]
for lo in range(4):
 for hi in range(lo+1,10):
  for odd in range(10):
   if odd in (lo,hi):continue
   delta=[lo-odd,hi-odd];levels={0,*delta}
   minimum=3 if sum(delta)==0 else 4
   if minimum==4:levels.add(-delta[0])
   assert len(levels)==minimum
   cases.append(dict(even=[lo,hi],odd=odd,minimum=minimum,relative_memory_levels=sorted(levels)))
# Stronger single memory bank, with six levels and no separate ancilla.
# labels 0..5 carry energies -1,0,1a,1b,2,3 (common shift irrelevant).
me=np.array([-1,0,1,1,2,3]); blank=2
states=list(it.product(range(3),range(6))); stateidx={v:i for i,v in enumerate(states)}
ma={(0,blank):(1,1),(2,blank):(1,4),(1,blank):(0,4),
    (0,1):(1,0),(0,4):(1,2),(2,1):(1,3),(2,4):(1,5),
    (1,1):(0,2),(1,4):(2,2)}
def en(x):return x[0]+me[x[1]]
seen=set(ma.values());assert len(seen)==len(ma)
for e in sorted(set(en(x) for x in states)):
 src=[x for x in states if en(x)==e and x not in ma]
 dst=[x for x in states if en(x)==e and x not in seen]
 assert len(src)==len(dst);ma.update(zip(src,dst))
Ubank=np.zeros((18,18),int)
for x,y in ma.items():
 assert en(x)==en(y);Ubank[stateidx[y],stateidx[x]]=1
Ebank=np.diag([en(x) for x in states]);Pb=np.eye(18,dtype=int)[:,[stateidx[(i,blank)] for i in range(3)]]
assert np.array_equal(Ubank.T@Ubank,np.eye(18)) and np.array_equal(Ubank@Ebank,Ebank@Ubank)
assert np.array_equal(Ubank@Ubank@Pb,Pb)
# Causal comb for same bank operation, first blank and second active subspace.
Vb1=np.zeros((3,6,3));Vb2=np.zeros((3,6,3,2))
for i in range(3):
 s,m=ma[(i,blank)];Vb1[s,m,i]=1
for i in range(3):
 for j,m in enumerate((1,4)):
  out,e=ma[(i,m)];assert (i==1)!=(out==1);Vb2[out,e,i,j]=1
Kb=np.einsum('ami,bejm->eaibj',Vb1[:,[1,4],:],Vb2).reshape(6,81)
Jb=Kb.T@Kb/9
assert np.allclose(Jb,J)
print(json.dumps(dict(six_level_bank_permutation_dimension=18,six_level_bank_energy_levels=me.tolist(),six_level_bank_cycle_identity_max=int(np.max(abs(Ubank@Ubank@Pb-Pb))),six_level_bank_comb_equal=bool(np.allclose(Jb,J)),autonomous_permutation_dimension=27,extra_clock_dimension=1,optional_explicit_clock_permutation_dimension=54,optional_explicit_clock_dimension=2,clockless_energy_commutator_max=int(np.max(abs(Uauto@Eauto-Eauto@Uauto))),clockless_cycle_identity_max=int(np.max(abs(Uauto@Uauto@Pa-Pa))),intermediate_memory_dimension=3,active_memory_levels=2,second_ancilla_dimension=3,energy_commutator_max=int(np.max(abs(W@E-E@W))),cycle_identity_max=int(np.max(abs(W@W@P-P))),comb_rank=int(np.linalg.matrix_rank(J)),comb_causality_residual=float(np.max(abs(red-np.kron(J1,np.eye(3)/3)))),uninterrupted_fidelity=fidelity(ks),parity_dephase_fidelity=fidelity(d),causal_break_odd_fidelity=fidelity(r),energy_spectrum_cases=len(cases),cases=cases),indent=2))
