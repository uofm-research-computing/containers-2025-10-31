# Simple GPU example
This example compiles components of a repository using CUDA and runs some commands from that repository.

## Setup
```
module load singularity
singularity build --fakeroot cuda_ubuntu.sif cuda_ubuntu.def
```

## Running interactively
```
srun -c 4 -p igpuq --mem=8G --pty bash
singularity run --nv --bind /project:/project --bind /scratch:/scratch cuda_ubuntu.sif
```

## Batch submission
```
sbatch cuda_ubuntu.sh
```

## Note
"/bin/sh" in ubuntu doesn't have "$RANDOM", but rpm based distributions redefine "/bin/sh" as "/bin/bash". Which was exactly why it didn't work during the presentation. Very unusual. Workaround being to just replace $RANDOM with a random set of digits. Better workaround would be to create a "#!/bin/bash" wrapper script, putting that in "/bin/my_runscript", and replace the run section contents with just "my_runscript".

This behavior can be tested with:
```
module load singularity
singularity pull docker://nvcr.io/nvidia/cuda:12.3.1-devel-ubuntu22.04
./test.sh #This will output a number
singularity exec --bind ${PWD}:${PWD} cuda_12.3.1-devel-ubuntu22.04.sif ./test.sh #This will output a new-line.
```
