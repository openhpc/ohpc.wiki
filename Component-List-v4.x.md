This page summarizes the packaged components available in the OpenHPC repository. These components are organized by groupings based on their general functionality, and links point to where additional information can be obtained for each component. Note that many of the 3rd party community libraries that are pre-packaged with OpenHPC are built using multiple compiler and MPI families. In these cases, the underlying RPM package names include delimiters identifying the development environment for which each package build is targeted.

### Administrative Tools:
- **`conman`** http://dun.github.io/conman
- **`docs`** https://github.com/openhpc/ohpc
- **`environment-modules`** https://envmodules.io
- **`examples`** https://github.com/openhpc/ohpc
- **`genders`** https://github.com/chaos/genders
- **`hpc-workspace`** https://github.com/holgerBerger/hpc-workspace
- **`lmod-defaults`** https://github.com/openhpc/ohpc
- **`lmod-defaults-gnu15-mpich-ofi`** https://github.com/openhpc/ohpc
- **`lmod-defaults-gnu15-mpich-ucx`** https://github.com/openhpc/ohpc
- **`lmod-defaults`** https://github.com/openhpc/ohpc
- **`lmod`** https://github.com/TACC/Lmod
- **`losf`** https://github.com/hpcsi/losf
- **`modules-defaults`** https://github.com/openhpc/ohpc
- **`mrsh`** https://github.com/chaos/mrsh
- **`nhc`** https://github.com/mej/nhc
- **`pdsh`** https://github.com/chaos/pdsh
- **`prun`** https://github.com/openhpc/ohpc
- **`test-suite`** https://github.com/openhpc/ohpc/tests

### Compiler Families:
- **`gnu15-compilers`** http://gcc.gnu.org/
- **`gnu16-compilers`** http://gcc.gnu.org/
- **`intel-oneapi-toolkit-release`** https://github.com/openhpc/ohpc
- **`Intel Compiler Compatibility Package`** https://github.com/openhpc/ohpc

### Development Tools:
- **`EasyBuild`** https://easybuilders.github.io/easybuild
- **`automake`** http://www.gnu.org/software/automake
- **`autoconf`** http://www.gnu.org/software/autoconf
- **`cmake`** https://cmake.org/
- **`cuda-devel`** https://github.com/openhpc/ohpc
- **`golang`** https://go.dev/
- **`hwloc`** http://www.open-mpi.org/projects/hwloc
- **`libtool`** http://www.gnu.org/software/libtool
- **`python3-Cython`** http://www.cython.org
- **`python3-scipy`** http://www.scipy.org/
- **`python3-numpy`** https://github.com/numpy/numpy
- **`python3-mpi4py`** https://github.com/mpi4py/mpi4py
- **`spack`** https://github.com/spack/spack
- **`valgrind`** http://www.valgrind.org/

### IO Libraries:
- **`adios2`** https://adios2.readthedocs.io/en/latest/index.html
- **`cubew`** http://www.scalasca.org/
- **`hdf5`** http://www.hdfgroup.org/HDF5
- **`netcdf-cxx`** http://www.unidata.ucar.edu/software/netcdf
- **`netcdf-fortran`** http://www.unidata.ucar.edu/software/netcdf
- **`netcdf`** http://www.unidata.ucar.edu/software/netcdf
- **`otf2`** http://score-p.org
- **`phdf5`** http://www.hdfgroup.org/HDF5
- **`pnetcdf`** http://cucis.ece.northwestern.edu/projects/PnetCDF
- **`sionlib`** https://apps.fz-juelich.de/jsc/sionlib/docu/index.html

### MPI Runtime/Transport Families:
- **`Intel MPI Compatibility Package`** https://github.com/openhpc/ohpc
- **`mpich-ofi`** http://www.mpich.org/
- **`mpich-ofi-gnu15`** http://www.mpich.org/
- **`mpich-ofi`** http://www.mpich.org/
- **`mpich-ucx`** http://www.mpich.org/
- **`mpich-ucx-gnu15`** http://www.mpich.org/
- **`mvapich2`** http://mvapich.cse.ohio-state.edu/
- **`mvapich2-gnu15`** http://mvapich.cse.ohio-state.edu/
- **`mvapich2`** http://mvapich.cse.ohio-state.edu/
- **`openmpi5`** http://www.open-mpi.org/
- **`openmpi5-gnu15`** http://www.open-mpi.org/
- **`openmpi5`** http://www.open-mpi.org/
- **`openmpi5-pmix`** http://www.open-mpi.org/
- **`ucx`** http://www.openucx.org/

### Parallel Libraries:
- **`boost`** http://www.boost.org/
- **`fftw`** http://www.fftw.org/
- **`hypre`** http://www.llnl.gov/casc/hypre
- **`mfem`** http://mfem.org/
- **`mumps`** http://graal.ens-lyon.fr/MUMPS
- **`opencoarrays`** http://www.opencoarrays.org/
- **`petsc`** http://www.mcs.anl.gov/petsc
- **`ptscotch`** https://gitlab.inria.fr/scotch/scotch
- **`scotch`** http://www.labri.fr/perso/pelegrin/scotch
- **`scalapack`** https://netlib.org/scalapack
- **`slepc`** http://slepc.upv.es/
- **`superlu_dist`** https://portal.nersc.gov/project/sparse/superlu
- **`trilinos`** https://trilinos.org/

### Performance Tools:
- **`dimemas`** https://tools.bsc.es/
- **`extrae`** https://tools.bsc.es/
- **`geopm`** https://geopm.github.io/
- **`imb`** https://software.intel.com/en-us/articles/intel-mpi-benchmarks
- **`likwid`** https://github.com/RRZE-HPC/likwid
- **`omb`** https://mvapich.cse.ohio-state.edu/benchmarks
- **`paraver`** https://tools.bsc.es/
- **`papi`** http://icl.cs.utk.edu/papi
- **`pdtoolkit`** http://www.cs.uoregon.edu/Research/pdt
- **`scalasca`** http://www.scalasca.org/
- **`scorep`** http://www.vi-hps.org/projects/score-p
- **`tau`** http://www.cs.uoregon.edu/research/tau/home.php

### Provisioning Tools:
- **`confluent`** https://hpc.lenovo.com/users/downloads/
- **`openchami`** https://openchami.org/
- **`warewulf`** https://github.com/warewulf/warewulf
- **`xcat`** https://xcat.org/

### Resource Management:
- **`flux-core`** https://github.com/flux-framework/flux-core
- **`flux-pmix`** https://github.com/flux-framework/flux-pmix
- **`flux-sched`** https://github.com/flux-framework/flux-sched
- **`flux-security`** https://github.com/flux-framework/flux-security
- **`magpie`** https://github.com/LLNL/magpie
- **`OpenPBS`** http://www.openpbs.org/
- **`pmix`** https://pmix.github.io/pmix
- **`slurm`** https://slurm.schedmd.com/

### Runtimes:
- **`charliecloud`** https://hpc.github.io/charliecloud

### Serial / Threaded Libraries:
- **`R`** http://www.r-project.org/
- **`cubelib`** http://www.scalasca.org/
- **`gotcha`** https://github.com/llnl/gotcha
- **`gsl`** http://www.gnu.org/software/gsl
- **`metis`** http://glaros.dtc.umn.edu/gkhome/metis/metis/overview
- **`opari2`** https://www.vi-hps.org/projects/score-p/
- **`openblas`** http://www.openblas.net/
- **`plasma`** https://icl.utk.edu/plasma/overview/index.html
- **`superlu`** http://crd.lbl.gov/~xiaoye/SuperLU