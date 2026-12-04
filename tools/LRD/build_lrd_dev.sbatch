#!/bin/bash
#SBATCH --job-name=build_lrd
#SBATCH --partition=normal
#SBATCH --output=/gpfs/dbi224/LRD/build_logs/build-%j.txt
#SBATCH --time=1:00:00
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=32G
# Build SWIFT (SPIN_JET_EAGLE-XL, MPI) in ~/opt/SWIFT-LRD-dev, same configure
# options as the runs so far. Usage: sbatch tools/LRD/build_lrd_dev.sbatch
set -e
module purge
module load gnu14/14.2.0 openmpi5/5.0.7 hwloc/2.12.0 libfabric/1.18.0 cmake/3.31.10 gsl/2.8 hdf5/1.14.6
module unload ucx; module load ucx/1.18.0-mt
cd /home/dbi224/opt/SWIFT-LRD-dev
[ -x configure ] || ./autogen.sh
if [ ! -f config.status ]; then
  ./configure --with-fftw=/home/dbi224/local/omp5/fftw3 --with-gsl=/opt/ohpc/pub/libs/gnu14/gsl/2.8 \
    --with-metis=/home/dbi224/local/omp5/METIS --with-parmetis=/home/dbi224/local/omp5/ParMETIS \
    --with-hdf5=/opt/ohpc/pub/libs/gnu14/hdf5/1.14.6/bin/h5cc --enable-mpi --enable-fof \
    --with-subgrid=SPIN_JET_EAGLE-XL --with-hydro=sphenix --with-kernel=wendland-C2
fi
make -j 16 2>&1 | grep -iE "error|warning: .*black_holes|black_holes.*warning" || true
make -j 16 >/dev/null
ls -la swift_mpi
git log -1 --oneline; git status --short | head
