"""Pass 12848b -- expand U(1)-allowed N71 Yukawa monomials (order <= 3+NB) over degenerate singlet copies and write
an Orbifolder 'create coupling' batch (space-group + R-charge rules are imposed by the Orbifolder)."""
import json, os, itertools, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NB = int(sys.argv[1]) if len(sys.argv) > 1 else 2
d = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12848_N71_higher_order_u1.json')))
rep2cls = {}
for fl in d['singlet_class_fields']:
    for f in fl: rep2cls[f] = fl
lines = set()
for tag in ('up', 'down'):
    for k, combos in d[tag].items():
        for cmb in combos:
            if len(cmb) > NB: continue
            # multiset of classes -> choose copies (multiset per class)
            from collections import Counter
            cnt = Counter(cmb)
            choices = [list(itertools.combinations_with_replacement(rep2cls[f], m)) for f, m in cnt.items()]
            for pick in itertools.product(*choices):
                lines.add(k + ' ' + ' '.join(x for p in pick for x in p) if pick else k)
lines = sorted(l.strip() for l in lines)
print(len(lines))
out = os.path.join(HERE, 'orbifolder_runs', 'N71_higher_order_scan.sh')
with open(out, 'w', newline='\n') as fh:
    fh.write('#!/bin/bash\ncd ~/orbi/bin\n{ printf \'cd N71\\ncd couplings\\n\'\n')
    for i in range(0, len(lines), 200):
        fh.write("  printf '" + ''.join('create coupling(%s)\\n' % l for l in lines[i:i+200]) + "'; sleep 2\n")
    fh.write("  sleep 20; printf 'exit\\nyes\\n'; } | env LD_LIBRARY_PATH=$HOME/orbi/local/lib ./orbifolder /tmp/N71.txt > /tmp/N71_ho.log 2>&1\n")
    fh.write("cp /tmp/N71_ho.log '/mnt/c/Repos/Theory of Everything/analysis/orbifolder_runs/'\n")
json.dump(lines, open(os.path.join(ROOT, 'data', 'explore_pass12848b_N71_batch.json'), 'w'))
