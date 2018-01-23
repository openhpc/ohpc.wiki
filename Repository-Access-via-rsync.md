The OpenHPC package repository supports the rsync protocol to ease local site mirroring. The following command will download OHPC v1.3 and all subsequent updates in that release series:
```
rsync -avzH --exclude src --exclude repocache --delay-updates \
     rsync://build.openhpc.community/OpenHPC/1.3/ 1.3
```