### Initial preparation steps for starting a new minor release (2.x)
1. create OBS Factory project for latest release, e.g. 2.5 -> OpenHPC:2.5:Factory
   - Copy project config from a previous release
   - update release tag attribute at the top of the file, e.g. for 2.5 -> Release: <CI_CNT>.<B_CNT>.ohpc.2.5
   - update project Meta settings to define build repositories
   - borrow config from earlier release, make sure to include search path of most recent ohpc release
1. Update ohpc-release-factory used by CI at https://obs.openhpc.community/project/show/OpenHPC:2.x:Dep:Release
   - update `%ohpc_micro_update` variable in the project config to match latest release
   - add/remove line to the _service file to kick off a rebuild of the release-factory package