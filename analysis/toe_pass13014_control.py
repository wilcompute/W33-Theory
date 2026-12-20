"""Pass 13014, part 6.  Larger random-CKM control of the quark core (variant u, heavy, heavy; 4 numbers for 6), at v'."""
import toe_pass13007_clean as K, json, os, sys
import numpy as np
from multiprocessing import Pool
if __name__ == "__main__":
    n = int(sys.argv[1]); v = [i for i, q in enumerate(K.V) if q == ("u", (1, 1))][0]; R = []
    with Pool(7) as P:
        for (sd, *_), B in P.imap_unordered(K.job, [(s, v, 0, 14, 1) for s in range(1001, 1001 + n)], chunksize=4): R.append(B[0][0])
    R = np.sort(R); print("n", n, "below 1.9 / 5 / 10 / 20:", [(R < c).sum() for c in (1.9, 5, 10, 20)], "smallest", R[:6]); json.dump(R.tolist(), open(os.path.join(K.ROOT, "data", "toe_pass13014_control.json"), "w"))
