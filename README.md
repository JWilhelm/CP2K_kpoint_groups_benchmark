# k-point groups of neighboring MPI ranks in CP2K

Inputs and outputs for the pull request "k-points: groups of neighboring MPI ranks" in [CP2K](https://github.com/cp2k/cp2k).

Systems: MoS₂ monolayer, PBE, TZVP-MOLOPT basis sets, 15 SCF steps. The SCF is not converged after these steps; the number of steps is fixed, so that all versions do the same work.

* `MoS2`: 6×6 supercell with 108 atoms, 4×4 k-points (8 k-points in the calculation), groups of 64 MPI ranks (`PARALLEL_GROUP_SIZE 64`).
* `MoS2_27_atoms`: 3×3 supercell with 27 atoms, 16×16 k-points (128 k-points in the calculation), groups of 8 MPI ranks (`PARALLEL_GROUP_SIZE 8`).

![Run time](kpoint_groups_MoS2.png)

In both folders:

* `run.inp`: input, `job.sh`: job script.
* `cp2k_master_<N>_nodes_run<i>`: the current CP2K master of 1 January 2027 (f5b345592).
* `this_pull_request_<N>_nodes_run<i>`: the same source with the pull request.
* `this_pull_request_first_version_<N>_nodes_run<i>`: the same source with the first version of the pull request, in which the first k-point group still received all real-space matrices and passed them on to the other groups (`rskp_capture`). Not shown in the figure.
* All outputs print the same revision, because the changes were not yet committed when the programs were built. All runs with the same cell and number of nodes were done in one job, one after the other.
* `run.out`: output of CP2K, `memory_per_rank_kB.txt`: largest memory of every MPI rank.

`MoS2_27_atoms_1_4_16_cores`: 3×3 supercell with 27 atoms, 6×6 k-points, on 1, 4 and 16 cores of one node, with groups of one or two MPI ranks, first version and final version of the pull request; the current CP2K master for 16 cores with groups of two ranks.

`MoS2_same_cores`: why the calculation is also faster on one node. If the pull request is run with every rank on the core on which the same member of the same k-point group runs with the current CP2K master, the diagonalization takes as long as with the current CP2K master (27 atoms 9.9 s, 108 atoms 36 s). The gain on one node comes only from the ranks of a group being on neighboring cores.

* `figure.py`: reads the run times from all outputs and draws the figure (mean of the runs).
* `regtests`: results of 23 regtest directories with k-points on 2, 4 and 6 MPI ranks and on 2 MPI ranks with 2 threads. With 6 ranks, two tests fail in the same way with the current CP2K master: `Al-kpoint-lan-smear-pgs2.inp` asks for three groups of 2 ranks for two k-points, which CP2K does not allow, and `LiH_gpw_none.inp` gives an energy with a relative difference of 2·10⁻¹⁰ (limit 10⁻¹⁰). The `current_cp2k_master` files are the same two directories with the current CP2K master.
