from heat import *
out=[]
for t in (.4,.2,.1):
    row=[t,calc(2048,t)[4],calc(2048,t,phase=0),calc(2048,t,phase=1)]
    print(row,flush=True)
    out.append(row)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')

ex=2*np.array(out[-1])-np.array(out[-2])
assert np.allclose(ex[1:],[-1/72,1-1/72,-1/72],atol=2.e-4)
