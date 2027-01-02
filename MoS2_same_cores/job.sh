#!/bin/bash -l
# sbatch job.sh: one node with 2 x 64 cores (AMD EPYC 7763), one MPI rank per core, inputs of ../MoS2_27_atoms and ../MoS2
# "on_cores_of_cp2k_master": every rank runs on the core on which the same member of the same k-point group runs with the current CP2K master
#SBATCH -N 1 --ntasks-per-node=128 --exclusive
export OMP_NUM_THREADS=1
cores() { seq 0 127 | awk -v g=$1 '{printf "%s%d", (NR>1?",":""), ($1%g)*(128/g)+int($1/g)}'; }  # g: ranks per k-point group
srun --cpu-bind=map_cpu:$(cores 8) <path>/this_pull_request/cp2k.psmp -i ../MoS2_27_atoms/run.inp -o 27_atoms_this_pull_request_on_cores_of_cp2k_master.out   # 64 instead of 8 for 108 atoms
srun --cpu-bind=cores <path>/this_pull_request/cp2k.psmp -i ../MoS2_27_atoms/run.inp -o 27_atoms_this_pull_request.out
srun --cpu-bind=cores <path>/cp2k_master/cp2k.psmp -i ../MoS2_27_atoms/run.inp -o 27_atoms_cp2k_master.out
