"""Build papers/life:  py -3 papers/life/build.py [--check].  Every claim needs an evidence file and must be cited in a section."""
import glob, json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..", "..")
def safe(t):
    """underscores outside formulas would stop TeX"""
    return "$".join(q if k % 2 else q.replace("\\_", "_").replace("_", "\\_").replace("^", "\\^{}") for k, q in enumerate(t.split("$")))


def load(): return json.load(open(os.path.join(H, "claims.json"), encoding="utf-8"))
def check():
    tex = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(H, "sections", "*.tex"))); ids = [c["id"] for c in load()]
    bad = [c["id"] + ": " + w for c in load() for w, t in (("unknown status", c["status"] not in ("theorem", "computed", "open", "withdrawn", "theorem and computed", "conditional theorem", "conditional theorem and computed", "conditional algebraic theorem and computed", "conditional bounds and computed", "conditional computation and obstruction", "conditional construction and checks", "conditional construction and computed", "conditional theorem and exact checks", "conditional theorem and numerical controls", "exact algebra and checks", "exact algebra and computed", "exact finite certificate", "obstruction theorem")), ("missing evidence", not os.path.exists(os.path.join(R, c["evidence"]))), ("not cited", "\\C{%s}" % c["id"] not in tex)) if t]
    return bad + (["repeated id"] if len(set(ids)) < len(ids) else [])
if __name__ == "__main__":
    b = check(); print("\n".join(b) or "claims: all evidence files exist, all cited")
    if b: sys.exit(1)
    if "--check" in sys.argv: sys.exit(0)
    row = " & ".join(["%s"] * 4) + chr(92) * 2 + "\n"
    open(os.path.join(H, "claims_table.tex"), "w", encoding="utf-8", newline="\n").write("".join(row % (c["id"], safe(c["claim"]), c["status"], safe(c["kill"])) for c in load()))
    subprocess.check_call([sys.executable, os.path.join(H, "figures.py")]); t = shutil.which("tectonic") or os.path.expanduser("~/tools/tectonic/tectonic.exe"); sys.exit(subprocess.call([t, "life.tex"], cwd=H))
