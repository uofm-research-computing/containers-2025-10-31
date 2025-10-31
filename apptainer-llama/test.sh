#!/bin/bash
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:1
#SBATCH --mem=16G
#SBATCH --partition=igpuq
#SBATCH --time=00:20:00

# Load the singularity module on bigblue
module load singularity

# Execute the GPU container:
singularity run --nv cuda_ubuntu_demo.sif 

