# k-point groups of neighboring MPI ranks in CP2K

Inputs and outputs for the pull request "k-points: groups of neighboring MPI ranks" in [CP2K](https://github.com/cp2k/cp2k).

System: MoS₂ monolayer, 6×6 supercell with 108 atoms, PBE, TZVP-MOLOPT basis sets, 4×4 k-points (8 k-points in the calculation), 15 SCF steps, groups of 64 MPI ranks (`PARALLEL_GROUP_SIZE 64`).

![Run time](kpoint_groups_MoS2.png)

* `MoS2/run.inp`: input, `MoS2/job.sh`: job script.
* `MoS2/cp2k_master_<N>_nodes_run<i>`: the current CP2K master of 1 January 2027 (f5b345592); `MoS2/this_pull_request_<N>_nodes_run<i>`: the same source with the change. Both outputs print the same revision, because the change was not yet committed when the program was built.
* `run.out`: output of CP2K, `memory_per_rank_kB.txt`: largest memory of every MPI rank.
* `figure.py`: run times of all runs and the figure (mean of the runs).
* `regtests`: results of 12 regtest directories with k-points on 4 and 6 MPI ranks. With 6 ranks, `Al-kpoint-lan-smear-pgs2.inp` asks for three groups of 2 ranks for two k-points, which CP2K does not allow (this check is not changed).
