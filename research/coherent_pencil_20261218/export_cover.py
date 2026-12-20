"""Export multiplication of the character-2 signed little group in the section used by little_groups.py."""
from signed_branch import *
i=2
H=[x for x in reps.values() if dual(x)[i]==i]
labels={key(k*h):(j,a) for j,h in enumerate(H) for a,k in enumerate(lift)}
def mul(a,b):
    j,k=labels[key(H[a%32]*H[b%32])]
    return j+32*((a//32)^(b//32)^int(W[i,k]<0))
T=[[mul(a,b) for b in range(64)] for a in range(64)]
assert sorted(T[0])==T[0]==list(range(64))
json.dump(T,open('cover_table.json','w'))
print('TABLE',json.dumps([r[:32] for r in T[:32]],separators=(',',':')))