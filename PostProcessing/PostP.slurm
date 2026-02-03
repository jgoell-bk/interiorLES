#!/bin/bash
#SBATCH --job-name=postprocess
#SBATCH -c 1
#SBATCH -n 1
#SBATCH --time=00:10:00
#SBATCH --mem=16G
#SBATCH --partition=serc
#SBATCH --mail-type=ALL

source ~/.bash_profile

module purge
module load system
module load libpng/1.6.53
module load openmpi/5.0.5
module load py-scipystack/1.0_py36

ml list

python3 ImagePostProcess.py
