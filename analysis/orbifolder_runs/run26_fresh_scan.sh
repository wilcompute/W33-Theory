#!/bin/bash
cd /home/wiljd/orbi/bin
for i in 5 6; do
  echo "create random orbifold from(Z6IIOrbifold_BHLR) if(inequivalent) save to(rnd_${i}.txt) #models(1500) use(0,1,0,0,0,0,0,0)" > prog_${i}.txt
  printf "load program(prog_${i}.txt)\n" > in_${i}.txt
  (cat in_${i}.txt; sleep 900; printf "exit\nyes\n") | env LD_LIBRARY_PATH=$HOME/orbi/local/lib ./orbifolder modelBHLR.txt > gen_${i}.log 2>&1 &
done
wait
cat rnd_5.txt rnd_6.txt > new_models.txt
python3 - <<'PY'
import re
txt=open('new_models.txt').read()
blocks=re.findall(r'begin model.*?end model',txt,re.S)
out=[re.sub(r'Label:.*','Label:N%d'%k,b,count=1) for k,b in enumerate(blocks)]
for c in range(0,len(out),25):
    open('ch26/c%03d.txt'%(c//25),'w').write('\n'.join(out[c:c+25])+'\n')
print(len(out))
PY
ls ch26/c*.txt | xargs -P 6 -I{} sh -c 'ulimit -v 900000; timeout 900 ./dump_spectra.sh {} {}.log'
echo ALLDONE > run26.done
