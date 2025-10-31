# Simple test
This is from the [Singularity guide](https://docs.sylabs.io/guides/3.7/user-guide/quick_start.html). 

## Setup
```
module load singularity
singularity pull library://lolcow
```

## Running the container's script
```
singularity run lolcow_latest.sif
```

## Browsing the environment
```
singularity shell lolcow_latest.sif
```

Take a look in /.singularity.d to see what the container performs when it starts up. `uname -a` is also an interesting command to see the host kernel. Just type `exit` and enter to leave the container's shell.

## Executing something different
This container runs `date | cowsay | lolcat` as an example. Try running the following:
```
echo Hello | singularity exec lolcow_latest.sif cowsay
``` 
