"""Tau-mass watcher for the lepton-triangle track (Pass 12736).
 - Lists the newest arXiv papers whose title or abstract mention the tau-lepton mass (export.arxiv.org API, no credentials).
 - Given a new measurement, prints its pull against the two triangle predictions:
   Koide Q = 2/3 -> m_tau = 1776.9690 MeV; flux delta = 2/9 -> 1776.9665 MeV (Pass 12734).
usage: py -3 analysis/tau_mass_watch.py [--mtau 1776.93 --sigma 0.09] [--n 8]"""
import argparse, re, sys, urllib.request, urllib.parse
try:
    sys.stdout.reconfigure(errors="replace")
except Exception:
    pass

PRED = {"Koide Q = 2/3": 1776.9690, "flux delta = 2/9": 1776.9665}
PDG = (1776.93, 0.09)


def arxiv(n):
    q = '(abs:"tau lepton mass" OR abs:"mass of the tau lepton" OR abs:"tau mass measurement" OR ti:"tau mass" OR ti:"tau-lepton mass") AND (cat:hep-ex OR cat:hep-ph)'
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(dict(search_query=q, sortBy="submittedDate", sortOrder="descending", max_results=n))
    req = urllib.request.Request(url, headers={"User-Agent": "toe-tau-watch/1.0"})
    xml = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    out = []
    for e in xml.split("<entry>")[1:]:
        t = re.search(r"<title>(.*?)</title>", e, re.S).group(1).split()
        d = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        i = re.search(r"<id>(.*?)</id>", e).group(1).rsplit("/", 1)[-1]
        out.append((d, i, " ".join(t)))
    return out


def pulls(m, s):
    return {k: (m - v) / s for k, v in PRED.items()}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--mtau", type=float); ap.add_argument("--sigma", type=float); ap.add_argument("--n", type=int, default=8)
    a = ap.parse_args()
    m, s = (a.mtau, a.sigma) if a.mtau else PDG
    for k, p in pulls(m, s).items():
        print(f"m_tau = {m} +- {s} MeV vs {k} ({PRED[k]}): {p:+.2f} sigma")
    try:
        for d, i, t in arxiv(a.n):
            print(f"{d}  {i}  {t[:110]}")
    except Exception as ex:  # offline is fine
        print("arXiv query failed:", ex)
