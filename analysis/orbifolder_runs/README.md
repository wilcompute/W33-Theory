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
