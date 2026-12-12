"""Watcher for the inputs that move the quartic-zero scale mu0 (Claude track, Pass 12915).
 Two modes:
   py -3 scripts/watch_mu0_inputs.py --since 2026-12-01
       queries the public arXiv API for new papers on the top-quark mass, alpha_s and FCC-ee top-threshold plans since the date
       (title/abstract keyword search; prints id, date, title). Network access required; fails soft.
   py -3 scripts/watch_mu0_inputs.py --mt 172.80 --smt 0.26 --as 0.1181 --sas 0.0007
       recomputes mu0, its log-spread, A's axion-mass band and its haloscope coverage for the given inputs (Pass 12913/12914 machinery),
       and prints what changed relative to the ledger baseline (M_t 172.80, alpha_s 0.1180).
 After a real input change: update the baseline here, rerun analysis/toe_ledger.py (see its change policy), and log the change."""
import argparse, json, math, os, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUERIES = ['ti:"top quark mass"', 'abs:"top-quark mass" AND abs:toponium', 'ti:"strong coupling" AND abs:"alpha_s"', 'abs:"FCC-ee" AND abs:"top threshold"']
# decisive A vs B' inputs (Pass 12917): Belle II mesogenesis searches, haloscopes over A's 20-700 ueV band, DESI/Euclid growth
DECISIVE = ['abs:mesogenesis', 'abs:"dark baryon" AND abs:Belle', 'abs:haloscope AND (abs:ALPHA OR abs:MADMAX OR abs:CADEx OR abs:BREAD)',
            'abs:"plasma haloscope"', 'abs:DESI AND abs:"f sigma_8"', 'abs:DESI AND abs:"growth rate"']


def arxiv(since, decisive=False):
    seen = {}
    for q in (QUERIES + DECISIVE if decisive else QUERIES):
        url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(dict(search_query=q, sortBy="submittedDate", sortOrder="descending", max_results=15))
        xml = None
        for attempt in range(3):                                         # retries: a single timeout must not abort the whole listing
            try:
                xml = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "quartic-zero-watcher/1.1"}), timeout=60).read(); break
            except Exception as e:
                err = e.__class__.__name__
                import time; time.sleep(3 * (attempt + 1))
        if xml is None:
            print(f"arXiv query failed after 3 tries ({err}): {q}"); continue
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for ent in ET.fromstring(xml).findall("a:entry", ns):
            d = ent.find("a:published", ns).text[:10]
            if d >= since:
                seen[ent.find("a:id", ns).text.split("/")[-1]] = (d, " ".join(ent.find("a:title", ns).text.split()))
    for k, (d, t) in sorted(seen.items(), key=lambda kv: kv[1][0], reverse=True):
        print(f"{d}  {k:16s} {t[:110]}")
    if not seen: print(f"no matching papers since {since}")


def recompute(mt, smt, a_s, sas):
    sys.path.insert(0, os.path.join(ROOT, "analysis"))
    src = open(os.path.join(ROOT, "analysis", "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
    G = {"__file__": os.path.join(ROOT, "analysis", "toe_pass12703_round.py")}
    exec(src, G)
    mu0 = G["mu0"]
    c = mu0(mt, a3=a_s); dmt = (math.log10(mu0(mt + 0.1, a3=a_s)) - math.log10(mu0(mt - 0.1, a3=a_s))) / 0.2
    das = (math.log10(mu0(mt, a3=a_s + 0.0003)) - math.log10(c)) / 0.0003
    s = math.hypot(dmt * smt, das * sas)
    base = 2.476e10
    import numpy as np
    ma = 230.0 * base / 10 ** np.random.default_rng(0).normal(math.log10(c), s, 400000)
    cov = lambda lo, hi: float(np.mean((ma >= lo) & (ma <= hi)))
    out = dict(mu0=c, dlog_dMt=dmt, dlog_das=das, sigma_log10=s, m_a_median=float(np.median(ma)), m_a_68=[float(np.percentile(ma, 16)), float(np.percentile(ma, 84))],
               coverage=dict(ALPHA=cov(20, 200), CADEx=cov(330, 460), BREAD=float(np.mean(ma >= 1000)), gap=cov(200, 330)))
    print(json.dumps(out, indent=1))
    print(f"mu0 changes by x{c / base:.2f} relative to the ledger baseline (2.48e10); A's m_t factor {dmt:.3f} (baseline 1.395)")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--since"); ap.add_argument("--decisive", action="store_true", help="also watch Belle II mesogenesis, haloscopes and DESI growth")
    ap.add_argument("--mt", type=float); ap.add_argument("--smt", type=float, default=0.26)
    ap.add_argument("--as", dest="a_s", type=float, default=0.1181); ap.add_argument("--sas", type=float, default=0.0007)
    a = ap.parse_args()
    if a.since: arxiv(a.since, a.decisive)
    if a.mt: recompute(a.mt, a.smt, a.a_s, a.sas)
    if not (a.since or a.mt): ap.print_help()
