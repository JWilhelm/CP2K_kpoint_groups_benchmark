# k-point groups of neighboring MPI ranks in CP2K

Inputs and outputs for the pull request "k-points: groups of neighboring MPI ranks" in [CP2K](https://github.com/cp2k/cp2k).

Systems: MoS₂ monolayer, PBE, TZVP-MOLOPT basis sets, 15 SCF steps. The SCF is not converged after these steps; the number of steps is fixed, so that all versions do the same work.

* `MoS2`: 6×6 supercell with 108 atoms, 4×4 k-points (8 k-points in the calculation), groups of 64 MPI ranks (`PARALLEL_GROUP_SIZE 64`).
* `MoS2_27_atoms`: 3×3 supercell with 27 atoms, 16×16 k-points (128 k-points in the calculation), groups of 8 MPI ranks (`PARALLEL_GROUP_SIZE 8`).

![Run time](kpoint_groups_MoS2.png)

Time of the expensive steps on 4 nodes with the current CP2K master, the first version and the current version of the pull request, with `RSKP_TRANSFORM GEMM` (default) and `FFT` (mean of two runs, black marks: single runs; the same for one node: `all_steps_1_node.png`):

![Expensive steps on 4 nodes](all_steps_4_nodes.png)

In both folders:

* `run.inp`: input, `job.sh`: job script.
* `cp2k_master_<N>_nodes_run<i>`: the current CP2K master of 1 January 2027 (f5b345592).
* `this_pull_request_<N>_nodes_run<i>`: the same source with the pull request.
* `this_pull_request_first_version_<N>_nodes_run<i>`: the same source with the first version of the pull request, in which the first k-point group still received all real-space matrices and passed them on to the other groups (`rskp_capture`). Not shown in the first figure.
* All outputs print the same revision, because the changes were not yet committed when the programs were built. All runs with the same cell and number of nodes were done in one job, one after the other.
* `run.out`: output of CP2K, `memory_per_rank_kB.txt`: largest memory of every MPI rank.

`MoS2_27_atoms_1_4_16_cores`: 3×3 supercell with 27 atoms, 6×6 k-points, on 1, 4 and 16 cores of one node, with groups of one or two MPI ranks, first version and final version of the pull request; the current CP2K master for 16 cores with groups of two ranks.

`MoS2_same_cores`: why the calculation is also faster on one node. If the pull request is run with every rank on the core on which the same member of the same k-point group runs with the current CP2K master, the diagonalization takes as long as with the current CP2K master (27 atoms 9.9 s, 108 atoms 36 s). The gain on one node comes only from the ranks of a group being on neighboring cores.

`MoS2_RSKP_TRANSFORM_FFT`, `MoS2_27_atoms_RSKP_TRANSFORM_FFT`: the two MoS₂ cells with `RSKP_TRANSFORM FFT`. In the first version of the pull request, the complete density matrix of every cell R was still summed over all k-point groups and passed through the first group. Time of `kpoint_density_transform` (mean of two runs):

| System | Nodes | Current CP2K master | First version | Pull request |
|---|---|---|---|---|
| 27 atoms | 1 | 2.9 s | 7.2 s | 2.8 s |
| 27 atoms | 4 | 4.2 s | 7.5 s | 4.5 s |
| 108 atoms | 1 | 4.1 s | 6.7 s | 2.1 s |
| 108 atoms | 4 | 3.9 s | 11.8 s | 5.0 s |

`GaAs_RSKP_TRANSFORM_FFT`: GaAs, two atoms, 12×12×12 k-points, groups of two MPI ranks, `RSKP_TRANSFORM FFT`.

`regtests_RSKP_TRANSFORM_FFT/energies_GEMM_FFT.txt`: 130 inputs of the CP2K regtests, run with the pull request on 4 MPI ranks with the full k-point grid and `PARALLEL_GROUP_SIZE 2`: total energy (hartree) with `RSKP_TRANSFORM GEMM` and `FFT`, and the difference. 120 agree within 10⁻⁹ hartree. Without numbers (8): the input needs a restart file or was made invalid by the changed keywords, not tested. The two inputs with LRI (`cc2_lri*`) differ by 1.2·10⁻⁴ hartree, in the same way with the current CP2K master.

* `steps.py`, `read_times.py`, `all_steps.py`: read the times of the expensive steps from all outputs (`steps.json`) and draw the figures with the three versions.
* `figure.py`: reads the run times from all outputs and draws the figure (mean of the runs).
* `regtests`: results of 23 regtest directories with k-points on 2, 4 and 6 MPI ranks and on 2 MPI ranks with 2 threads. With 6 ranks, two tests fail in the same way with the current CP2K master: `Al-kpoint-lan-smear-pgs2.inp` asks for three groups of 2 ranks for two k-points, which CP2K does not allow, and `LiH_gpw_none.inp` gives an energy with a relative difference of 2·10⁻¹⁰ (limit 10⁻¹⁰). The `current_cp2k_master` files are the same two directories with the current CP2K master.
