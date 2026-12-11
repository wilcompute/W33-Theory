# Orbifolder runs (pass 12818)

These steps reproduce the Z6-II k_Y scan without sudo, in WSL Ubuntu.

1. Get the prebuilt C++ Orbifolder 1.2 (64-bit) from https://orbifolder.hepforge.org/program/ (arXiv:1110.5229). It needs only `libgsl.so.0`.
2. Build GSL 1.16 into user space, which provides that soname: `./configure --prefix=$HOME/orbi/local && make && make install`. Run the Orbifolder with `LD_LIBRARY_PATH=$HOME/orbi/local/lib`.
3. Generate random models. Use 4 processes, starting each a few seconds apart so the time-based seeds differ. Each runs:
   `create random orbifold from(Z6IIOrbifold_BHLR) if(inequivalent) save to(rnd_i.txt) #models(1500) use(0,1,0,0,0,0,0,0)`.
   The shift and the Wilson lines are all random; the second shift is zero, as Z6-II requires.
4. Relabel the models uniquely and split them into 25-model chunks. Dump each chunk with `dump_spectra.sh CHUNK OUT.log`, at most 6 in parallel, with `ulimit -v 900000`. The WSL VM has 7 GB, and larger chunks or more parallel processes crashed it.
5. Run `python analysis/explore_pass12818_orbifolder_kY.py <dumps>`. The output is `data/explore_pass12818_orbifolder_kY.json`.

As a validation, `modelBHLR.txt` (Buchmüller–Hamaguchi–Lebedev–Ratz) should give a minimum of k_Y = 5/3.

## Coupling scans (pass 12848)

Each `create coupling(...)` forks a child process. Sending thousands at once exhausted the 7 GB VM. Two more traps:
- The parent reports a finished child (`PID n done: ... k couplings created`) only when it reads more input. Feed blank lines while waiting.
- After stdin closes, the parent spins on its prompt. Kill it once every child has reported.

`N71_higher_order_scan.sh` and `scan27/scan27_yukawa.sh` do all of this. They send 30 to 70 couplings per session, run at most 3 sessions in parallel, and keep model files out of `/tmp`, which WSL can clear.
`run27_fresh_scan.sh` generated the 8000-model scan; its outputs are in `scan27/`.
