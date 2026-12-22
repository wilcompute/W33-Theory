from pathlib import Path
import itertools,math,json,collections
ns={'__file__':__file__}
exec(Path(__file__).with_name('frame_selection_graph.py').read_text().split('# verify original graph')[0],ns)
F=ns['F'];modes,bracket,idx,rp,orth=ns['modes'],ns['bracket'],ns['idx'],ns['rp'],ns['orth']
G1=[p for p in modes(2) if sum(p[0])+31*p[1]==1]
pairs=[tuple(idx[rp(p[0])] for p in (i,j,c)) for i,j in itertools.combinations(G1,2) for c,k in [bracket(i,j)] if k]
def ps(f):
    return [0 if (f>>i&1 or f>>j&1) else (2 if f>>k&1 else 1) for i,j,k in pairs]
T=.5;mu=4.;J=8.;om=[math.sqrt(1+T**(2*i)) for i in range(3)]
hist=[collections.Counter(ps(f)) for f in F]
soft=[i for i,h in enumerate(hist) if h=={1:3,2:4}];hard=[i for i,h in enumerate(hist) if h=={0:7}]
def spin_overlap(a,b):return .5*(1+(1+T**(a+b))/(om[a]*om[b]))
def calc(f,kind,N=12):
    old=ps(f);value=0.;bound=0.;maxchanged=0;checks=0
    for r in range(120):
        new=ps(f^(1<<r));changed=[(a,b) for a,b in zip(old,new) if a!=b];maxchanged=max(maxchanged,len(changed))
        bare=mu if f>>r&1 else J*(8-(orth[r]&f).bit_count())-mu
        assert bare in (4.,28.)
        floor=bare+sum((-.0-1 if kind=='spin' else .5)*(om[b]-om[a]) for a,b in changed)
        assert floor>0
        if kind=='spin':
            options=[[(0.,spin_overlap(a,b)),(2*om[b],1-spin_overlap(a,b))] for a,b in changed];tail=0
        else:
            options=[];tail=0
            for a,b in changed:
                z=.5*math.log(om[b]/om[a]);s=math.tanh(z)**2;norm=1/math.cosh(z)
                options.append([(2*n*om[b],norm*math.comb(2*n,n)/4**n*s**n) for n in range(N+1)])
                tail+=norm*s**(N+1)/(1-s)
        for comb in itertools.product(*options):
            E=floor+sum(x[0] for x in comb);prob=math.prod(x[1] for x in comb)
            value-=prob/E;checks+=1
        bound+=tail/floor
    return {'second_order_shift':value,'oscillator_truncation_bound':bound,'max_changed_auxiliaries':maxchanged,'intermediate_terms':checks}
out={'bare_uniform':-(8/mu+112/(4*J-mu)),'parameters':{'mu':mu,'J':J,'t':T}}
out['soft_boson']=[{'frame':i,**calc(F[i],'boson')} for i in soft]
out['hard_spin']=[{'frame':i,**calc(F[i],'spin')} for i in hard]
print(json.dumps(out,indent=2))
