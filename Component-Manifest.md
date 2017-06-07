This page summarizes the packaged components available in this OpenHPC release. These components are organized by groupings based on their general functionality, and each links to the web URL where additional information can be obtained for the component. Note that many of the 3rd party community libraries that are pre-packaged with OpenHPC are built using multiple compiler and MPI families. In these cases, the underlying RPM package names include delimiters identifying the development environment for which each package build is targeted.

### admin:
* [conman](http://dun.github.io/conman) (0.2.7)
* [docs](https://github.com/openhpc/ohpc) (1.3)
* [examples](https://github.com/openhpc/ohpc) (1.4)
* [ganglia](http://ganglia.sourceforge.net) (3.7.2)
* [genders](https://github.com/chaos/genders) (1.22)
* [lmod](https://github.com/TACC/Lmod) (6.5.11)
* [losf](https://github.com/hpcsi/losf) (0.53.0)
* [mrsh](https://github.com/chaos/mrsh) (2.12)
* [nagios](http://www.nagios.org) (4.3.1)
* [nagios-plugins](https://www.nagios-plugins.org) (2.1.1)
* [pdsh](http://sourceforge.net/projects/pdsh) (2.31)
* [prun](https://github.com/openhpc/ohpc) (1.1)
* [test-suite](https://github.com/openhpc/ohpc/tests) (1.3)

### compiler-families:
* [gnu-compilers](http://gcc.gnu.org) (5.4.0)
* [intel-compilers-devel](https://github.com/openhpc/ohpc) (2017)

### dev-tools:
* [R_base](http://www.r-project.org) (3.3.2)
* [autoconf](http://www.gnu.org/software/autoconf) (2.69)
* [automake](http://www.gnu.org/software/automake) (1.15)
* [libtool](http://www.gnu.org/software/libtool) (2.4.6)
* [numpy](http://sourceforge.net/projects/numpy) (1.11.1)
* [scipy](http://www.scipy.org) (0.19.0)
* [valgrind](http://www.valgrind.org) (3.11.0)

### distro-packages:
* [lua-bit](http://bitop.luajit.org) (1.0.2)
* [lua-filesystem](http://keplerproject.github.com/luafilesystem) (1.6.3)
* [lua-posix](https://github.com/luaposix/luaposix) (33.2.1)

### io-libs:
* [adios](http://www.olcf.ornl.gov/center-projects/adios) (1.11.0)
* [hdf5](http://www.hdfgroup.org/HDF5) (1.8.17)
* [netcdf-cxx](http://www.unidata.ucar.edu/software/netcdf) (4.2.1)
* [netcdf-fortran](http://www.unidata.ucar.edu/software/netcdf) (4.4.4)
* [netcdf](http://www.unidata.ucar.edu/software/netcdf) (4.4.1.1)
* [phdf5](http://www.hdfgroup.org/HDF5) (1.8.17)

### lustre:
* [lustre-client](https://wiki.hpdd.intel.com) (2.9.0)

### mpi-families:
* [intel-mpi-devel](https://github.com/openhpc/ohpc) (2017)
* [mpich](http://www.mpich.org) (3.2)
* [mvapich2](http://mvapich.cse.ohio-state.edu/overview/mvapich2) (2.2)
* [mvapich2-psm2](http://mvapich.cse.ohio-state.edu/overview/mvapich2) (2.2)
* [openmpi](http://www.open-mpi.org) (1.10.6)
* [openmpi-psm2](http://www.open-mpi.org) (1.10.6)

### parallel-libs:
* [boost](http://www.boost.org) (1.63.0)
* [fftw](http://www.fftw.org) (3.3.4)
* [hypre](http://www.llnl.gov/casc/hypre) (2.11.1)
* [mumps](http://mumps.enseeiht.fr) (5.0.2)
* [petsc](http://www.mcs.anl.gov/petsc) (3.7.5)
* [superlu_dist](http://crd-legacy.lbl.gov/~xiaoye/SuperLU) (4.2)
* [trilinos](http://trilinos.sandia.gov/index.html) (12.10.1)

### perf-tools:
* [imb](https://software.intel.com/en-us/articles/intel-mpi-benchmarks) (4.1)
* [mpiP](http://mpip.sourceforge.net) (3.4.1)
* [papi](http://icl.cs.utk.edu/papi) (5.4.3)
* [pdtoolkit](http://www.cs.uoregon.edu/Research/pdt) (3.23)
* [scalasca](http://www.scalasca.org) (2.3.1)
* [scorep](http://www.vi-hps.org/projects/score-p) (3.0)
* [sionlib](http://www.fz-juelich.de/ias/jsc/EN/Expertise/Support/Software/SIONlib/_node.html) (1.7.0)
* [tau](http://www.cs.uoregon.edu/research/tau/home.php) (2.26)

### provisioning:
* [warewulf-cluster-node](http://warewulf.lbl.gov) (3.7pre)
* [warewulf-cluster](http://warewulf.lbl.gov) (3.7pre)
* [warewulf-common](http://warewulf.lbl.gov) (3.7pre)
* [warewulf-ipmi](http://warewulf.lbl.gov) (3.7pre)
* [warewulf-provision](http://warewulf.lbl.gov) (3.7pre)
* [warewulf-provision-server](http://warewulf.lbl.gov) (3.7pre)
* [warewulf-vnfs](http://warewulf.lbl.gov) (3.7pre)

### rms:
* [munge](http://dun.github.io/munge) (0.5.12)
* [pbspro](https://github.com/pbspro/pbspro) (14.1.0)
* [slurm](http://slurm.schedmd.com) (16.05.10)

### runtimes:
* [ocr](https://xstack.exascale-tech.com/wiki) (1.0.1)
* [ocr](https://xstack.exascale-tech.com/wiki) (1.0.1)

### serial-libs:
* [gsl](http://www.gnu.org/software/gsl) (2.2.1)
* [metis](http://glaros.dtc.umn.edu/gkhome/metis/metis/overview) (5.1.0)
* [openblas](http://www.openblas.net) (0.2.19)
* [superlu](http://crd.lbl.gov/~xiaoye/SuperLU) (5.2.1)