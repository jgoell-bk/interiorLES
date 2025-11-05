#!/bin/bash
#SBATCH --job-name=charles
#SBATCH -N 1
#SBATCH -n 32
#SBATCH --time=96:00:00
#SBATCH --mem 128G
#SBATCH --partition=serc
#SBATCH --mail-type=ALL
#SBATCH --output=charles.out

export CTI_LICENSE=$HOME/Cascade/license.dat

source ~/.bash_profile
module purge
module load system
module load libpng/1.6.44
module load openmpi/5.0.5

ml list

echo "Executing charles from $(pwd)"
CHARLES_FILE="../standard/charles.in"

mpiexec -- $CTI_CASCADE/bin/charles_helm.exe -i $CHARLES_FILE #> charles.out