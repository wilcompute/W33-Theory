"""Pass 13122d: more seeds at the edge of the cliff (new seeds 11..22), plain copier against the evolved one of toe_pass13122_film."""
import json, numpy as np
from multiprocessing import Pool
from toe_pass13115_soup import ANC
from toe_pass13122_film import one
if __name__ == "__main__":
    g = np.array(json.load(open("data/toe_pass13122_film.json"))[0]["champion"])
    with Pool(8) as p: R = p.map(one, [(k, 800, w, s, f, 1800) for w in (.23, .24, .25, .26) for k, f in (("plain", ANC), ("skilled", g)) for s in range(11, 23)], chunksize=1)
    for r in R: r.pop("history")
    json.dump(R, open("data/toe_pass13122_cliff.json", "w"), indent=1)
    for w in (.23, .24, .25, .26):
        for k in ("plain", "skilled"): q = [r for r in R if r["kind"] == k and r["wipe"] == w]; print(w, k, "skill above 3 at the end:", sum(r["late_skill"] > 3 for r in q), "/", len(q), [round(r["late_skill"], 1) for r in q])
