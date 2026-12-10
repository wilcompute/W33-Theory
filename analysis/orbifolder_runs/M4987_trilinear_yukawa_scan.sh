#!/bin/bash
cd ~/orbi/bin
Q="F_3 F_89 F_104 F_149 F_18"
D3="F_6 F_10 F_11 F_20 F_33 F_38 F_53 F_59 F_60 F_88 F_96 F_108 F_133 F_135 F_147 F_151 F_12 F_22 F_39 F_52 F_61 F_66 F_76 F_86 F_97 F_143"
H="F_1 F_2 F_8 F_21 F_27 F_28 F_41 F_45 F_46 F_54 F_55 F_79 F_83 F_90 F_102 F_105 F_126 F_127 F_145 F_146 F_150"
{
 printf 'cd M4987\ncd couplings\n'
 for q in $Q; do for d in $D3; do for h in $H; do printf "create coupling($q $d $h)\n"; done; done; sleep 20; done
 sleep 60
 printf 'print superpotential\n'
 sleep 20
 printf 'cd ..\ncd ..\nexit\nyes\n'
} | env LD_LIBRARY_PATH=$HOME/orbi/local/lib timeout 1200 ./orbifolder /tmp/M4987.txt > /tmp/M4987_yuk.log 2>&1
grep -c "couplings created" /tmp/M4987_yuk.log; grep "1 couplings created\|[2-9] couplings created" /tmp/M4987_yuk.log | head; sed -n '/print superpotential/,$p' /tmp/M4987_yuk.log | grep -v '^/> $' | head -80
