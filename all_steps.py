# all steps of the MoS2 runs: CP2K master, first version, now (reads steps.json)
import json,matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family":"Liberation Sans","font.size":9.5,"axes.titlesize":10.5})
D=json.load(open("steps.json")); C=["0.62","#d95f02","#1f77b4"]; L=["Current CP2K master","First version of this pull request","This pull request now"]
N=["Whole calculation","Diagonalization\n(cp_cfm_heevd)","Products with the inverse\nCholesky factor of S(k)\n(cp_cfm_triangular_multiply)","Inverse of the Cholesky\nfactor (cp_cfm_triangular_invert)","Occupation numbers\n(kpoint_set_mo_occupation)","Density matrix to real space\n(kpoint_density_transform)","Kohn-Sham and overlap matrix\nto the k-points\n(kpoint_operator_prepare)","Part of it: rskp_capture","Density on the grid\n(calculate_rho_elec)","Matrix elements of the\npotential (integrate_v_rspace)"]
P={"108":[("MoS2","(a) 108 atoms, RSKP_TRANSFORM GEMM (default)"),("MoS2_RSKP_TRANSFORM_FFT","(b) 108 atoms, RSKP_TRANSFORM FFT")],
   "27":[("MoS2_27_atoms","(c) 27 atoms, RSKP_TRANSFORM GEMM (default)"),("MoS2_27_atoms_RSKP_TRANSFORM_FFT","(d) 27 atoms, RSKP_TRANSFORM FFT")]}
def bars(a,rows,names,step):
    for i,v in enumerate(rows):
        for j in range(3):
            y=i+(j-1)*.27; a.barh(y,sum(v[j])/2,.27,color=C[j],edgecolor="black",linewidth=.4,label=L[j] if i==0 else None); a.plot(v[j],[y]*2,"|",color="black",ms=4,mew=.9)
    a.set_yticks(range(len(rows))); a.set_yticklabels(names); a.set_ylim(len(rows)-.5,-.5)
    a.set_xlim(0,max(max(x) for r in rows for x in r)*1.05); a.xaxis.set_major_locator(MultipleLocator(step)); a.grid(True,axis="x",color="0.85",linewidth=.5); a.set_axisbelow(True)
def draw(cells,n,name):
    fig=plt.figure(figsize=(10.4,7.6*len(cells)+.5)); H=7.6*len(cells)+.5
    gs=fig.add_gridspec(len(cells),1,left=.225,right=.985,top=1-.95/H,bottom=.55/H,hspace=.17)
    for c,cell in enumerate(cells):
        g=gs[c].subgridspec(2,2,height_ratios=[1,8.6],hspace=.13,wspace=.06)
        for k,(key,t) in enumerate(P[cell]):
            r=[v for _,v in D[f"{key} {n}"]]
            a=fig.add_subplot(g[0,k]); bars(a,r[:1],N[:1] if k==0 else [""],10); a.set_title(t,loc="left")
            b=fig.add_subplot(g[1,k]); bars(b,r[1:],N[1:] if k==0 else [""]*9,10 if n==1 and cell=="108" else 5 if n==4 else 2); b.set_xlabel("Time (s)")
    h,l=a.get_legend_handles_labels(); fig.legend(h,l,loc="upper center",ncol=3,frameon=True,fancybox=False,edgecolor="black",facecolor="white",framealpha=1,bbox_to_anchor=(.6,1-.08/H),fontsize=10.5)
    fig.savefig(name,dpi=150); plt.close(fig)
draw(["108","27"],4,"all_steps_4_nodes.png"); draw(["108","27"],1,"all_steps_1_node.png"); draw(["108"],4,"steps_108_atoms_4_nodes.png")
