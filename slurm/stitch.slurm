#!/bin/bash
#SBATCH --job-name=stitch
#SBATCH -c 1
#SBATCH -N 1
#SBATCH -n 24
#SBATCH --time=00:30:00
#SBATCH --mem=192G
#SBATCH --partition=serc
#SBATCH --mail-type=ALL
#SBATCH --output=stitch.out

source ~/.bash_profile 
module purge
module load system
module load libpng/1.6.44
module load openmpi/5.0.5

ml list
LOCAL_FOLDER=$(basename "`pwd`")

STITCH_FILE="../standard/stitch.in"

echo "Executing stitch from $(pwd)"
mpiexec -- $CTI_CASCADE/bin/stitch.exe -i $STITCH_FILE
