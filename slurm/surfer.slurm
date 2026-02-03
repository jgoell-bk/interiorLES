#!/bin/bash
#SBATCH --job-name=stitch
#SBATCH -c 1
#SBATCH -N 1
#SBATCH -n 4
#SBATCH --time=00:10:00
#SBATCH --mem=32G
#SBATCH --partition=serc
#SBATCH --mail-type=ALL

source ~/.bash_profile
echo $CTI_LICENSE
module purge
module load system
module load libpng/1.6.53
module load openmpi/5.0.5

ml list

$CTI_CASCADE/bin/surfer.exe -i ./surfer.in
