"""Plot the three distinct observables in the native-composition tests."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


root = Path(__file__).resolve().parent
def read(path):
    return json.loads((root/path).read_text(encoding="utf-8"))


exchange = read("resource/exchange.json")["correlated_exchange"]["data"]
ports = read("planar_ports.json")
tensor = read("tensor/dirac.json")["massive"]
fig, (a, b, c) = plt.subplots(1, 3, figsize=(12, 3.6), layout="constrained")
teal, clay = "#116675", "#ad4c27"
n = [r["sites"] for r in exchange]
a.plot(n, [-r["completion_density"] for r in exchange], "o-", color=teal,
       label="−completion slope")
a.plot(n, [r["yield_slope_density"] for r in exchange], "s--", color=clay,
       label="Shared-label yield slope")
a.set(xscale="log", xticks=[8,32,128,512], xticklabels=["8","32","128","512"],
      xlabel="Physical ports", ylabel="First variation (nats per port)", title="Neighboring exchangeable pairs")
a.legend(frameon=False, fontsize=8)
bars = b.bar(["Square layers", "Triangular layers"], [ports["eta_square"], ports["eta_triangle"]],
             width=.56, color=[teal, clay])
b.bar_label(bars, fmt="%.5f", padding=3, fontsize=9)
b.set(ylim=(0,.036), ylabel="Vacuum coefficient (nats per area)", title="One transmission lattice")
freq = [r["omega"] for r in tensor]
values = [r["pure_shear_modular"][4] for r in tensor]
c.plot(freq, values, "o-", color=teal, label="Positive tilt, modular")
c.plot(freq, [-v for v in values], "s-", color=clay, label="Negative tilt, modular")
c.axhline(0, color="#41474a", linestyle=":", label="Priced area change")
c.set(xlabel="Pair frequency (mass units)", ylabel="Response per unit shell amplitude",
      title="Dirac vacuum, pure shear", xticks=freq, ylim=(-.40,.35))
c.legend(frameon=False, fontsize=8, loc="lower left")
for ax in (a,b,c):
    ax.spines[["top","right"]].set_visible(False)
fig.savefig(root/"composition_tests.png", dpi=170)
