"""Run time of the whole calculation and of the diagonalization (cp_cfm_heevd): mean of all runs, read from the outputs."""
import glob
import re
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9})
systems = (("MoS2_27_atoms", "27 atoms, 128 $\\mathregular{\\it{k}}$-points, groups of 8 ranks", 10, 5, 40, 20),
           ("MoS2", "108 atoms, 8 $\\mathregular{\\it{k}}$-points, groups of 64 ranks", 20, 10, 90, 45))


def mean_time(folder, version, nodes, routine):
    times = [float(re.findall(rf"^ {routine} .* ([\d.]+)$", open(f).read(), re.M)[-1])
             for f in sorted(glob.glob(f"{folder}/{version}_{nodes}_nodes_run*/run.out"))]
    print(folder, version, nodes, "nodes", routine, times, "mean", round(sum(times)/len(times), 2))
    return sum(times)/len(times)


fig, axes = plt.subplots(2, 2, figsize=(5.0, 4.5))
for row, (folder, name, step_total, step_diag, top_total, top_diag) in zip(axes, systems):
    for a, routine, what, step, top in ((row[0], "CP2K", "Whole calculation", step_total, top_total),
                                        (row[1], "cp_cfm_heevd", "Diagonalization", step_diag, top_diag)):
        for x, version, color, label in ((-0.2, "cp2k_master", "0.6", "Current CP2K master"), (0.2, "this_pull_request", "#1f77b4", "This pull request")):
            a.bar([x, x + 1], [mean_time(folder, version, n, routine) for n in (1, 4)], 0.38, color=color, edgecolor="k", lw=.6, label=label)
        letter = "abcd"[list(axes.flat).index(a)]
        a.set_title(f"({letter}) {what}", loc="left", fontsize=9)
        a.set_xticks([0, 1], ["1 node", "4 nodes"]); a.set_ylabel("Run time (s)"); a.set_ylim(0, top)
        a.yaxis.set_major_locator(MultipleLocator(step)); a.grid(True, axis="y", color="0.85", lw=.5); a.set_axisbelow(True)
axes[0, 0].legend(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=7.5, loc="upper left", borderaxespad=0.3)
axes[0, 0].set_ylim(0, 50)
fig.tight_layout(rect=(0, 0, 1, 0.965), h_pad=2.8)
for row, (_, name, *_) in zip(axes, systems):
    fig.text(0.5, row[0].get_position().y1 + 0.065, "MoS$_2$, " + name, ha="center", fontsize=9, fontweight="bold")
fig.savefig("kpoint_groups_MoS2.png", dpi=200)
