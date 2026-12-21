"""Pass 13030, part 2b.  Massless-top-partner limit with the top coupling matched: S3 -> S3/1000 and x_u scanned near y_t(v')."""
import json, numpy as np
import clock_refit as C
O = []
C.S3F[0] = 1000.; C.PROF[:] = [1, 1, 1]
for xu in (.525, .530, .535, .540, .545):
    C.xu = xu; c, q = C.fit(C.p0, [1, 1, 0, 1, 1, 1, 1, 1, 1, 1]); O.append((xu, c)); print("x_u", xu, "S3/1000 chi2", round(c, 3), flush=True)
json.dump(O, open("clock_refit2.json", "w"), indent=1)
