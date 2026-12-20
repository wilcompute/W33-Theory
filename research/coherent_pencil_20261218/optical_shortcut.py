"""Reverse graph-state synthesis. Free ternary local complementations between CZ steps."""
import numpy as np,json,itertools
def lc(A,v,t):
    B=(A+t*np.outer(A[v],A[v]))%3
    np.fill_diagonal(B,0)
    return B
def solve():
    A=np.array(json.load(open('optical_graph.json'))['record']['matrix'])
    todo=[(A,[])];seen=set()
    for cost in range(9):
        nxt=[]
        for M,path in todo:
            key=M.astype(np.int8).tobytes()
            if key in seen:continue
            seen.add(key)
            edges=list(zip(*np.triu(M,1).nonzero()))
            if not edges:return dict(cost=cost,path=path,seen=len(seen))
            for i in range(6):
                if np.count_nonzero(M[i])<2:continue
                for t in (1,2):
                    N=lc(M,i,t)
                    if np.count_nonzero(N)<=np.count_nonzero(M):
                        todo.append((N,path+[['LC',i,t]]))
            for i,j in edges:
                N=M.copy();N[i,j]=N[j,i]=0
                nxt.append((N,path+[['CZ',int(i),int(j),int(M[i,j])]]))
        # Heuristic, prioritize sparse remaining diagrams
        todo=sorted(nxt,key=lambda x:np.count_nonzero(x[0]))[:1800]
if __name__=='__main__':print(json.dumps(solve(),indent=2))
