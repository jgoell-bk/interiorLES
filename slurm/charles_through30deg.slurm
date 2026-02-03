#!/bin/bash
#SBATCH --job-name=charles
#SBATCH -n 128
#SBATCH --time=8:00:00
#SBATCH --mem 128G
#SBATCH --partition=serc
#SBATCH --mail-type=ALL
#SBATCH --output=charles_30deg.out

export CTI_LICENSE=$HOME/Cascade/license.dat

source ~/.bash_profile
module purge
module load system
module load libpng/1.6.53
module load openmpi/5.0.5

ml list

echo "Executing charles from $(pwd)"
CHARLES_FILE="../standard/charles_through30deg.in"

mpiexec -- $CTI_CASCADE/bin/charles_helm.exe -i $CHARLES_FILE #> charles_30deg.out
