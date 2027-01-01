import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family":"Liberation Sans","font.size":9})
# seconds, every run: total run time and diagonalization (cp_cfm_heevd), on 1 and 4 nodes
runs={"master":{"total":[[73.305,75.753,73.875],[48.547,45.609]],"diag":[[35.905,36.787,36.077],[18.877,17.820]]},
      "pr":{"total":[[67.030,65.814,66.970,66.060],[32.352,31.513]],"diag":[[31.755,31.553,31.726,31.727],[8.380,8.193]]}}
d={v:{k:[sum(x)/len(x) for x in runs[v][k]] for k in runs[v]} for v in runs}
fig,ax=plt.subplots(1,2,figsize=(5.0,2.5))
for a,k,t,m in ((ax[0],"total","(a) Whole calculation",20),(ax[1],"diag","(b) Diagonalization",10)):
    a.bar([-0.2,0.8],d["master"][k],0.38,color="0.6",edgecolor="k",lw=.6,label="Current CP2K master")
    a.bar([0.2,1.2],d["pr"][k],0.38,color="#1f77b4",edgecolor="k",lw=.6,label="This pull request")
    a.set_xticks([0,1],["1 node","4 nodes"]); a.set_title(t,loc="left",fontsize=9); a.set_ylabel("Time (s)"); a.yaxis.set_major_locator(MultipleLocator(m))
    a.grid(True,axis="y",color="0.85",lw=.5); a.set_axisbelow(True)
ax[0].set_ylim(0,110); ax[1].set_ylim(0,55)
ax[0].legend(frameon=True,fancybox=False,edgecolor="black",facecolor="white",framealpha=1,fontsize=8,loc="upper right")
fig.tight_layout(); fig.savefig("kpoint_groups_MoS2.png",dpi=200)
