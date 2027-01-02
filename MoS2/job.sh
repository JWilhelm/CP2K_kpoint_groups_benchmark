#!/bin/bash -l
# sbatch -N <1 or 4> job.sh: nodes with 2 x 64 cores (AMD EPYC 7763), one MPI rank per core; the three programs one after the other in the same job, twice
#SBATCH --ntasks-per-node=128 --exclusive
export OMP_NUM_THREADS=1
for run in 1 2; do for version in cp2k_master this_pull_request_first_version this_pull_request; do
  d=${version}_${SLURM_NNODES}_nodes_run$run; mkdir -p $d; cp run.inp $d; cd $d
  srun --cpu-bind=cores bash -c "/usr/bin/time -o memory.\$SLURM_PROCID -f '%M' <path>/$version/cp2k.psmp -i run.inp -o run.out"; cd ..
done; done
