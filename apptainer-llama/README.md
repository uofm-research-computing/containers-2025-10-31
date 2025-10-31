# LLAMA on slurm with singualarity/apptainer and jupyter notebook
Run a large language model on bigblue. You can use the CPUs (using the non-cuda ubuntu image), but you will get much more acceleration using the GPU. This container definition uses the cuda 12.3 ubuntu 22 image for the GPU.

## Building the image
Run the following to get the model:
```
wget https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGUF/resolve/main/llama-2-7b-chat.Q4_K_M.gguf
```

Build the containers with:
```
singularity build cuda_ubuntu_demo.sif cuda_ubuntu_demo.def
```

The 'cuda_ubuntu_demo.sif' container is a GPU container that requires the '--nv' option when it is executed

## Running Jupyter notebook
Add the full location of the container, like `/project/$USER/bigblue-containers/apptainer-llama/cuda_ubuntu_demo.sif`, to the jupyter notebook "Singularity Image" text box. Allocate 1 GPU in igpuq or agpuq partitions. Increase memory to at least 16 GB.

Click "Launch" button to submit the job. Once the job starts, you can select "Connect to Jupyter Notebook" in the "My interactive sessions" page at the top.

Now you are in jupyter notebook. Feel free to look through the ollama.cpp documentation.

## Running the example
Modify the 'test.sh' file for the resources you want to allocate (GPUs, CPUs, Memory, time limits). Also, you can pick a 'sif' file that you want to try or just run both as the given batch file does. Run the job with:
```
sbatch test.sh
```

Check if the job is running with the 'squeue' command:
```
squeue -u $USER
```

If the job doesn't show up, check the completion with the 'sacct' command (if it completed in the last 24 hours):
```
sacct -u $USER
```

Check the slurm output file 'slurm-####.out' to see the output, from the directory that 'sbatch' was run, with your favorite editor or download the file.

## Citations/Data sets
[How to guide for docker](https://ralph.blog.imixs.com/2024/03/19/how-to-run-llms-in-a-docker-container/)

[Data set for model](https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGUF)

[Dockerhub cuda images](https://hub.docker.com/r/nvidia/cuda)

[Singularity/Apptainer GPU flag](https://apptainer.org/docs/user/1.0/gpu.html)

[Singularity/Apptainer build guide](https://apptainer.org/docs/user/1.0/build_a_container.html)

[NGC CUDA container](https://catalog.ngc.nvidia.com/orgs/nvidia/containers/cuda?version=12.3.1-devel-ubuntu22.04)

[ollama.cpp python api](https://github.com/abetlen/llama-cpp-python)
