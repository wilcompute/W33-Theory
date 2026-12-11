import re, sys, json, collections
txt = open(sys.argv[1]).read()
out = {}
for lab in re.findall(r'=== MODEL (\S+) ===', txt)[::2]:
    b = txt.split(f'=== MODEL {lab} ===')[2].split('=== MODEL')[0]
    m = re.search(r'print summary\s*\n\s*Gauge group in vev-configuration "TestConfig1": (.*)\n', b)
    if not m: continue
    gg = m.group(1).strip()
    if not gg.startswith('SU(3) x SU(3) x SU(3) and'): continue
    net = collections.Counter()
    for n, r in re.findall(r'^\s*(\d+) \(([^)]*)\)_l', b, re.M):
        v = [int(re.match(r'\s*(-?\d+)', x).group(1)) for x in r.split(',')]
        vis, hid = v[:3], v[3:]
        hd = 1
        for x in hid: hd *= abs(x)
        if all(abs(x) == 1 for x in vis): continue
        conj = [-x if abs(x) == 3 else x for x in vis]
        c = max(tuple(vis), tuple(conj)); net[c] += int(n) * hd * (1 if c == tuple(vis) else -1)
    net = {str(k): v for k, v in sorted(net.items()) if v}
    out[lab] = dict(gauge=gg, net=net)
    print(lab, gg, net)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
