### Overview of building package in OBS

For each OpenHPC release, a set of components are identified for build within our distributed OBS infrastructure. In general, a GitHub issue tracker should be created for each component and associated with the appropriate [milestone](https://github.com/openhpc/ohpc/milestones) version. 

Prior to committing changes to the underlying .spec file for a given component, the package needs to registered with the associated project in our OBS instance. Once this step is completed by an OBS administrator, the `obs_ready` label will be added to the issue tracker.  At this point, you are free to begin submitting updates in git; when changes land on the current version branch, a webhook will automatically trigger builds in OBS for the relevant component.


