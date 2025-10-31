# BigBlue NAMD using NGC container
The following example is a modification of the NGC guide to use NAMD with GPUs on the University of Memphis BigBlue cluster. This example uses shared memory processing (SMP) with distributed GPU devices on a single node.

## Introduction
First, clone the repository:
```
git clone https://github.com/uofm-research-computing/bigblue-namd-ngc.git
cd bigblue-namd-ngc.git
```

Then run the pull script:
```
bash pull.sh
```

The script does two things:

1. Retrieves, upacks, and modifies the apoa1 benchmark gzipped files.
2. Pulls the namd 3.0.1 docker image using singularity's "pull" command.

Now, move the image and "run.sh" batch script into our apoa1 working directory:
```
mv namd_3.0.1.sif run.sh apoa1/
cd apoa1 
```

## Running
Check the "run.sh" script for resources you want to use, specifically CPUs per task "-c" and Generic ResourcES number of GPUs "--gres=gpu". You can use 1 or 2, but make sure you keep them equal to one another for optimal job starting time. The two job environment variables "SLURM_CPUS_PER_TASK" and "CUDA_DEVICES" will be set automatically when the job is running. Singularity (apptainer) is a module on the cluster that is also included in the "run.sh" batch script. Submit with:
```
sbatch run.sh
```

## Results
Check the results in the "slurm_*.out" file. You can also use VMD to visualize the results.

## Citations and other reading material

[NAMD NGC](https://catalog.ngc.nvidia.com/orgs/hpc/containers/namd?version=3.0.1)

[singularity and docker](https://docs.sylabs.io/guides/latest/user-guide/singularity_and_docker.html)
