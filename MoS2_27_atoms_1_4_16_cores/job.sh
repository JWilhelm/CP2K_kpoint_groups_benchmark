#!/bin/bash -l
# sbatch job.sh <number of cores> <MPI ranks per k-point group>: one node with 2 x 64 cores (AMD EPYC 7763), one MPI rank per core
#SBATCH -N 1 --ntasks-per-node=128 --exclusive
export OMP_NUM_THREADS=1
for run in 1 2; do for version in this_pull_request_first_version this_pull_request; do
  d=${version}_$1_cores_groups_of_$2_run$run; mkdir -p $d; cp run_groups_of_$2.inp $d/run.inp; cd $d
  srun --exact -n $1 -c 1 --mem=0 --cpu-bind=cores bash -c "/usr/bin/time -o memory.\$SLURM_PROCID -f '%M' <path>/$version/cp2k.psmp -i run.inp -o run.out"; cd ..
done; done
