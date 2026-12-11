#!/bin/bash
# Pass 12848: larger fresh Z6-II scan, 4 generators x 2000 models, starts staggered by 7 s so the time-based seeds differ.
cd /home/wiljd/orbi/bin
mkdir -p ch27
for i in 7 8 9 10; do
  echo "create random orbifold from(Z6IIOrbifold_BHLR) if(inequivalent) save to(rnd_${i}.txt) #models(2000) use(0,1,0,0,0,0,0,0)" > prog_${i}.txt
  printf "load program(prog_${i}.txt)\n" > in_${i}.txt
  (cat in_${i}.txt; sleep 1700; printf "exit\nyes\n") | env LD_LIBRARY_PATH=$HOME/orbi/local/lib ./orbifolder modelBHLR.txt > gen_${i}.log 2>&1 &
  sleep 7
done
wait
md5sum rnd_*.txt > rnd_md5.txt
cat rnd_7.txt rnd_8.txt rnd_9.txt rnd_10.txt > new_models27.txt
python3 - <<'PZ'
import re
txt=open('new_models27.txt').read()
blocks=re.findall(r'begin model.*?end model',txt,re.S)
# drop exact duplicates (identical model text up to label)
seen=set(); out=[]
for b in blocks:
    key=re.sub(r'Label:.*','',b)
    if key in seen: continue
    seen.add(key); out.append(b)
out=[re.sub(r'Label:.*','Label:P%d'%k,b,count=1) for k,b in enumerate(out)]
for c in range(0,len(out),25):
    open('ch27/c%03d.txt'%(c//25),'w').write('\n'.join(out[c:c+25])+'\n')
print(len(blocks),len(out))
open('ch27/count.txt','w').write('%d %d\n'%(len(blocks),len(out)))
PZ
ls ch27/c*.txt | xargs -P 6 -I{} sh -c 'ulimit -v 900000; timeout 900 ./dump_spectra.sh {} {}.log'
echo ALLDONE > run27.done
