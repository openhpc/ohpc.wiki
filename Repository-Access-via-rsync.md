The OpenHPC package repository supports the rsync protocol to ease local site mirroring. The following command will download all of the binary RPMs and repo metadata from OHPC v1.3, as well as subsequent updates in that release series:
```
rsync -avzHKL --exclude src --exclude repocache --delay-updates \
     rsync://build.openhpc.community/OpenHPC/1.3/ 1.3
```