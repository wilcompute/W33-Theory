"""LinkedIn slides (PDF, 4:5) for the Life paper.  usage: slides.py OUT.pdf"""
import json, sys, textwrap
from pathlib import Path
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
D = lambda n: json.loads((Path(__file__).resolve().parents[2] / "data" / f"toe_pass{n}.json").read_text())
A, B, INK, SOFT, BG = "#257de0", "#f47230", "#14202e", "#5a6675", "#fbfaf7"; plt.rcParams.update({"font.family": "Segoe UI", "font.size": 17, "axes.facecolor": "none", "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": INK, "pdf.fonttype": 42}); N = 8


def page(i, head, body="", y=.60, hs=43, w=36, dark=False):
    f = plt.figure(figsize=(8, 10), facecolor=INK if dark else BG); c = "white" if dark else INK
    f.text(.09, .90, head, fontsize=hs, weight="bold", color=c, va="top", linespacing=1.12)
    f.text(.09, y, "\n\n".join(textwrap.fill(p, w) for p in body.split("|")) if body else "", fontsize=27, color="#d5dde6" if dark else INK, va="top", linespacing=1.3)
    f.text(.09, .045, "Life  ·  Wil Dahn", fontsize=14, color="#9fb0c2" if dark else SOFT); f.text(.91, .045, f"{i}/{N}", fontsize=14, color="#9fb0c2" if dark else SOFT, ha="right"); return f


def boxes(f, y, fill, n=8):
    for k in range(n): f.patches.append(plt.Rectangle((.09 + k * .104, y), .085, .068, transform=f.transFigure, facecolor=A if k < fill else "white", edgecolor=A, lw=2))


with PdfPages(sys.argv[1]) as out:
    f = page(1, "What does\nlife eat?", "In a world that never erases anything, my answer is: blank memory.", y=.62, hs=66, w=30, dark=True); boxes(f, .27, 3); out.savefig(f, facecolor=f.get_facecolor())
    f = page(2, "A soup of\ntiny programs", "I filled small digital worlds with short, random strings of code.|The laws inside never erase. No creatures are written into the rules.|Then I watched what survived.", y=.68); out.savefig(f, facecolor=BG)
    f = page(3, "Copying needs\nan empty page", "Programs that copy themselves appeared.|But they lasted only where blank memory kept arriving. Without it, they had nothing to write on.", y=.68); boxes(f, .22, 6); out.savefig(f, facecolor=BG)
    f = page(4, "Pay for skill,\nand skill evolves"); ax = f.add_axes([.12, .33, .76, .27]); ax.barh([1, 0], [5, 0], color=[A, B], height=.5); ax.set_yticks([]); ax.set_xticks([]); ax.set_xlim(0, 5.6); ax.set_ylim(-.5, 1.7); ax.spines["bottom"].set_visible(False); ax.text(0.05, 1.32, "Blank memory as a reward for skill", fontsize=20, color=INK); ax.text(0.05, .32, "Same amount, handed out by chance", fontsize=20, color=INK); ax.text(5.08, 1, "5 of 5", va="center", fontsize=20, weight="bold", color=INK); ax.text(.08, 0, "0 of 5", va="center", fontsize=20, weight="bold", color=INK)
    f.text(.09, .69, "Worlds that learned the hardest task:", fontsize=23, color=INK); f.text(.09, .25, textwrap.fill("Blank memory works like food.", 36), fontsize=25, color=INK, va="top"); out.savefig(f, facecolor=BG)
    f = page(5, "Seal the world,\nand life ends"); ax = f.add_axes([.16, .36, .74, .33]); d = [r for r in D("13118_closed") if r["kind"] == "pantry"]
    for M, c, lab, xy in ((50, "#8fbdf3", "small supply", (330, 18.3)), (100, A, "twice as much", (760, 14.6)), (200, "#0f3f7a", "four times", (1330, 11.6))): h = np.array(next(r for r in d if r["pantry"] == M and r["seed"] == 1)["history"]); y = np.convolve(np.pad(h[:, 1], 3, mode="edge"), np.ones(7) / 7, "valid"); ax.plot(h[:, 0], 100 * y, color=c, lw=3); ax.text(*xy, lab, fontsize=17, color=INK)
    ax.set_ylim(0, 22); ax.set_xlim(0, 3100); ax.set_xlabel("time (rounds)"); ax.set_ylabel("copiers (% of the world)"); f.text(.09, .265, textwrap.fill("Life died out in all 15 worlds I followed to the end. Twice the blank memory gave about twice the lifespan.", 38), fontsize=23, color=INK, va="top", linespacing=1.3); out.savefig(f, facecolor=BG)
    f = page(6, "Greed beats\nthrift", "Programs that saved their blank memory lasted 8 times longer.|But when everyone shared one supply, greed evolved in every world.", y=.68); ax = f.add_axes([.09, .13, .80, .24]); ax.barh([1, 0], [13000, 1600], color=[A, B], height=.42); ax.axis("off"); ax.set_xlim(0, 15500); ax.set_ylim(-.4, 1.7); ax.text(0, 1.28, "Thrifty", fontsize=20, color=INK); ax.text(0, .28, "Greedy", fontsize=20, color=INK); ax.text(13200, 1, "13,000", va="center", fontsize=20, weight="bold", color=INK); ax.text(1800, 0, "1,600 rounds", va="center", fontsize=20, weight="bold", color=INK); out.savefig(f, facecolor=BG)
    f = page(7, "Time uses up\nthe same thing", "In simple quantum models, every lasting record of the past costs blank memory.|Blank memory plus records always adds up to the same.|The beginning is the moment when every page is still empty.", y=.68); boxes(f, .16, 0); out.savefig(f, facecolor=BG)
    f = page(8, "What makes\nsomething alive?", "Copying itself? Getting better? Something else? Tell me in the comments.|These are small models, made with AI tools and not peer reviewed. The paper starts from zero and shows what failed, too. Free to read: link in the comments.", y=.66, dark=True); out.savefig(f, facecolor=f.get_facecolor())
