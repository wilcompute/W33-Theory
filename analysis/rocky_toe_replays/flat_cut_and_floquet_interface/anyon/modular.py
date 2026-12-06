import numpy as np
from replay import group,table,maplabels

def modular(gr,T):
    E,index,M,I,one,*_=gr
    blocks=[]
    for C,H,ci,chars,conj,ds in T:
        blocks.append({x:{y:chars[:,ci[M[M[I[t]][y]][t]]]
                          for y in range(len(E)) if M[x][y]==M[y][x]}
                       for x,t in conj.items()})
    data=[]
    for i,(C,_,_,ch,_,_) in enumerate(T):
        row=[]
        for j,(D,_,_,dh,_,_) in enumerate(T):
            A=np.zeros((len(ch),len(dh)),complex)
            for a in C:
                for b in D:
                    if b in blocks[i][a]:
                        A+=np.outer(blocks[i][a][b],blocks[j][b][a]).conj()
            row.append(A/len(E))
        data.append(np.concatenate(row,axis=1))
    S=np.concatenate(data,axis=0)
    assert np.max(np.abs(S@S.conj().T-np.eye(len(S))))<1e-7
    return S

if __name__=='__main__':
    F,G=group(True),group(False); FT,GT=table(F),table(G)
    labels=maplabels(F,G,FT,GT)
    gt=[(i,j) for i,(_,_,_,c,_,_) in enumerate(GT) for j in range(len(c))]
    perm=[gt.index(y) for x,y in labels]
    S,R=modular(F,FT),modular(G,GT)
    err=np.max(np.abs(S-R[np.ix_(perm,perm)]))
    assert err<1e-8
    print(f'{len(S)**2} modular S entries agree under the map; maximum residual = {err:.3e}')
