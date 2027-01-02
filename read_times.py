import re,sys,os
B=""
V=["cp2k_master","this_pull_request_first_version","this_pull_request"]
def read(f):
    t={};on=False
    for l in open(f,errors="replace"):
        if "SUBROUTINE" in l and "CALLS" in l: on=True;continue
        if on:
            p=l.split()
            if len(p)==7 and re.match(r"^[\d.]+$",p[6]): t[p[0]]=(int(p[1]),float(p[3]),float(p[4]),float(p[5]),float(p[6]))
    return t
def table(c,n,what):
    d=[[read(f"{B}{c}/{v}_{n}_nodes_run{r}/run.out") for r in(1,2)] for v in V]
    names=set().union(*[set(x) for v in d for x in v]); T=d[0][0]["CP2K"][4]
    k={"total":4,"self":2}[what]; z=(0,0,0,0,0)
    m={s:[[x.get(s,z)[k] for x in v] for v in d] for s in names}
    return m,T,d
if __name__=="__main__":
    for c in sys.argv[2:]:
        for n in(4,1):
            m,T,d=table(c,n,sys.argv[1])
            print(f"\n## {c} {n} node(s), {sys.argv[1]} time max over ranks (run1 run2): master | first | now")
            a=lambda x:sum(x)/2
            rows=[(s,v) for s,v in m.items() if max(a(x) for x in v)>=.05*T or max(a(v[1]),a(v[2]))-a(v[0])>.15]
            for s,v in sorted(rows,key=lambda r:-max(a(x) for x in r[1])):
                f=" <-- SLOWER" if a(v[2])-a(v[0])>max(.1,.05*a(v[0])) else ""
                print(f"{s:42s}"+" | ".join(f"{x[0]:7.2f}{x[1]:7.2f}" for x in v)+f" | {a(v[2])-a(v[0]):+7.2f}"+f)
