# times of the expensive steps of all MoS2 runs (two runs each) -> steps.json
import json, read_times as c
S=[("CP2K","Whole calculation"),("cp_cfm_heevd","Diagonalization"),("cp_cfm_triangular_multiply","Transformation to orthogonal basis:\nproducts"),("cp_cfm_triangular_invert","Transformation to orthogonal basis:\ninverse"),
("kpoint_set_mo_occupation","Occupation numbers"),("kpoint_density_transform","Density matrix, k-points to real space"),("kpoint_operator_prepare","Kohn-Sham and overlap matrix,\nreal space to k-points"),("rskp_capture","Of this: rskp_capture"),
("calculate_rho_elec","Density on the grid"),("integrate_v_rspace","Matrix elements of the potential")]
out={}
for cfg in("MoS2","MoS2_27_atoms","MoS2_RSKP_TRANSFORM_FFT","MoS2_27_atoms_RSKP_TRANSFORM_FFT"):
    for n in(4,1):
        m,T,d=c.table(cfg,n,"total")
        out[f"{cfg} {n}"]=[[l,[m[s] [i] if s in m else [0,0] for i in range(3)]] for s,l in S]
json.dump(out,open("steps.json","w"))
for k,v in out.items():
    print(k); [print("   %-50s"%l.replace("\n"," ")," | ".join("%6.2f"%(sum(x)/2) for x in t)) for l,t in v]
