import json,pathlib,concurrent.futures,subprocess,sys
p=pathlib.Path(__file__).parent.resolve()
seed=[781379,873331,123721,568321,188723,693731,793291,485981]
def job(args):
 return json.loads(subprocess.check_output(['node','replica.js','base.js',*(str(v) for v in args)],cwd=p))
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='exact': jobs=[(2,200000,s+101020,64,k,'swap',48) for s in seed for k in ['straight','bend']]
 elif mode=='main': jobs=[(5,480000,s+358125+o*271831,1422,k,m,64) for s in seed for k in ['straight','bend'] for o,m in enumerate(['swap','fixed'])]
 elif mode=='gibbs': jobs=[(5,280000,s+1293129,1422,k,'gibbs',64) for s in seed[:4] for k in ['straight','bend']]
 elif mode=='none': jobs=[(5,340000,s+913129,1422,k,'none',64) for s in seed[:4] for k in ['straight','bend']]
 else: raise ValueError(mode)
 with concurrent.futures.ThreadPoolExecutor(6) as x:
  for r in x.map(job,jobs): print(json.dumps(r),flush=True)
