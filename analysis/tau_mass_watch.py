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
    """simple per-phrase queries (the single nested boolean query timed out at the arXiv API in the 2026-12-07 cloud run), retried"""
    import time
    phrases = ['abs:"tau lepton mass"', 'abs:"mass of the tau lepton"', 'abs:"tau mass measurement"', 'ti:"tau mass"', 'ti:"tau-lepton mass"']
    seen = {}
    for q in phrases:
        url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(dict(search_query=q, sortBy="submittedDate", sortOrder="descending", max_results=n))
        req = urllib.request.Request(url, headers={"User-Agent": "toe-tau-watch/1.1"})
        xml = None
        for attempt in range(3):
            try:
                xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace"); break
            except Exception:
                time.sleep(3 * (attempt + 1))
        if xml is None:
            continue
        for e in xml.split("<entry>")[1:]:
            t = re.search(r"<title>(.*?)</title>", e, re.S).group(1).split()
            d = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
            i = re.search(r"<id>(.*?)</id>", e).group(1).rsplit("/", 1)[-1]
            cats = re.findall(r'<category term="([^"]+)"', e)
            if any(c.startswith("hep-") for c in cats):
                seen[i] = (d, i, " ".join(t))
    return sorted(seen.values(), reverse=True)[:n]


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
