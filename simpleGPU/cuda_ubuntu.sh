#!/bin/bash
#SBATCH -c 4
#SBATCH --mem=4G
#SBATCH --partition=igpuq
#SBATCH --gres=gpu:1

module load singularity

singularity run --nv --bind /project:/project --bind /scratch:/scratch cuda_ubuntu.sif
