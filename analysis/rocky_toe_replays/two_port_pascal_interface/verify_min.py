"""Check saved minimum-weight witnesses directly against the ambient checks."""
from orbit_activation import table,vectors
from paired_activation import dot

def main():
    V,O,A,B=table(); idx={v:i for i,v in enumerate(V[3])};S=set(map(idx.get,O[0]))
    W=[]
    for line,checks in zip(open('min_weights.txt'),(A,B)):
        prefix,body=line.strip().split(';')
        assert 'min weight 64, words 4782969' in prefix
        v={int(i):int(a) for i,a in map(lambda t:t.split(':'),body.split())}
        assert len(v)==64 and all((V[3][i]&O[0][0]).bit_count()>=4 or
                                  (V[3][i]&O[0][1]).bit_count()>=4 for i in v)
        assert not any(sum(v.get(i,0) for i in vectors(row))%3 for row in checks)
        W.append(tuple(sum(1<<i for i,a in v.items() if a==k) for k in (1,2)))
        print(prefix[0], 'propagation coordinates:', len(set(v)&S))
    assert dot(*W)==1
    print('Direct check: both commute with ambient checks, mutual pairing 1 mod 3')
if __name__=='__main__':main()
