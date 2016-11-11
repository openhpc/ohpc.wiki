_DRAFT IN PROGRESS_

# Introduction
This area houses the latest info/tips regarding the ARM tech preview included in the OpenHPC 1.2 release from November 2016.
The packages are targeted at 64-bit server platforms, it is being released as a _Tech Preview_ initially as there are some known issues around provisioning and a subset of development platforms on the target distributions versions and hardware platforms.

The information on this page is intended to suppliment the AARCH64 OpenHPC Installation Guides for SLES-12-SP1 and CentOS-7.2, in particular the provisioning steps outlined with Warewulf (most of the steps in sections 4.3 thru 4.9), which are not directly usable without additional modification to the PXE boot configuration.

# Specific Known Package Issues
* GSL: a small subset of tests performed with the GSL library failed precision releated tests. This is currently attributed to the fact that the tests included in GSL are tuned for x86 which does 80-bit extended precision.
* PAPI: hardware counter availability may not be available depending on the underlying ARM platform
* MPI: available hardware for this Tech Preview release was ethernet only. The available MPI stacks reflect this test environment.
* mpiP: appears to have trouble collecting certain information in certain scenarios causing it to fail integration tests
* Hypre and SuperLU-dist: The libraries build but when linking test applications there are unresolved symbols.
* Nagios and Ganglia: don't work on SLES-12-SP1 due to missing PHP5 dependencies
* Warewulf: the ARM Standard Base Boot Requirements and Standard Base System Architecture requires specific UEFI support duirng the boot process which doesn't seem to be compatible with the way warewulf currently autoprovisions worker nodes.  There is a work-around, but it requires some manual intervention during installation and deployment of the nodes.

# Distro Notes

## SLES 12 SP1

SLES 12 SP1 AARCH64 support was a Beta release which has now been supersceded by the commercial release of 64-bit ARM support in SLES 12 SP2.  However, in order to match the x86_64 versions of the packages we built and tested against this beta for the 1.2 release of OpenHPC.  If you were not already part of the SLES 12 SP1 beta, you may have trouble getting access to the necessary base OS installation.  We are in the process of validating that these packages may be used on SLES 12 SP2 and hope to move to the commercially avaialble release in the next version of OpenHPC.

## CentOS 7.2

64-bit ARM support has been made available as an altarch variation of the CentOS 7.2 release.  There is some information [here](https://wiki.centos.org/SpecialInterestGroup/AltArch/AArch64) and ISO images available [here](http://mirror.centos.org/altarch/7.2.1511/os/aarch64/).  You will also need to acquire access to certain EL7 packages in order to complete a full installation of OpenHPC.

# Package Notes

## PAPI

## Lustre

## Hypre & Superlu_dist

## mvapich

## Nagios & Ganglia

## Warewulf Provisioning


# Platform Notes

## Cavium ThunderX

## Xgene Mustang

## Softiron Seattle