"""Conditional link budget for one Tao pair encoded into two three-qutrit blocks."""
from cavity_route import *
def verify():
    V=np.zeros((3,3,3,3),int)
    for i,x in itertools.product(range(3),repeat=2):V[x,(x+i)%3,(x+2*i)%3,i]=1
    for j in range(3):
        M=np.moveaxis(V,j,0).reshape(3,9,3)
        for a,b in itertools.product(range(3),repeat=2):
            assert np.array_equal(M[a].T@M[b],np.eye(3)*(a==b))
    # Decoder on remaining shares maps (u,v) to (lost value, logical i).
    for lost in range(3):
        j,k=[i for i in range(3) if i!=lost]
        outputs=set()
        for u,v in itertools.product(range(3),repeat=2):
            i=(v-u)*pow(k-j,-1,3)%3;x=(u-j*i)%3
            outputs.add(((x+lost*i)%3,i))
            assert V[x,(x+i)%3,(x+2*i)%3,i]==1
        assert len(outputs)==9
    for i,k,x,y in itertools.product(range(3),repeat=4):
        assert (sum((x+j*i)*(y+j*k) for j in range(3))+i*k)%3==0
    return dict(single_block_KL=27,phase_checks=81)
def majority(p):return p*p*(3-2*p)
def main():
    src=run(100,.95,.998,.01)['survivors'];rows=[]
    for C,e,s in [(20,.98,.02),(100,.995,.02),(100,.995,.1),(500,.999,.02)]:
        a=evaluate(C,e,s,.01,src)
        for passes in [0,12,48]:
            p=a['filtered']['survival']*.999**(2*passes)
            f=majority(p)
            rows.append(dict(C=C,eta=e,sigma=s,passes=passes,source_good=a['good'],herald=a['herald'],
                source_conditional=a['fidelity'],pair=p,encoded=f,raw_yield=a['good']*p,
                encoded_yield=a['good']*f,required_joint_encoder_decoder=p/f,
                max_false_source_per_trial=a['herald']-a['good'],
                source_only_purity_floor=a['good']*f/(a['good']*f+a['herald']-a['good']),
                echo_offset_process=a['phase_offset']['conditional_process']))
    return dict(checks=verify(),survivors=src,rows=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
