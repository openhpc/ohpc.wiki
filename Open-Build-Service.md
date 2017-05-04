OpenHPC utilizes the Open Build Service (https://build.openhpc.community) for packaging and distribution. OBS provides a command line interface (`osc`) that maintainers and developers may find useful. SLES users will find the osc package in the SDK repository, and CentOS users can install it thusly:

`# yum install http://download.opensuse.org/repositories/openSUSE:/Tools/CentOS_7/noarch/osc-0.157.2-205.1.noarch.rpm`

Once installed, `osc` can be used to checkout the OpenHPC OBS repository with no additional credentials required. To facilitate this, a configuration file is required (`.oscrc`) and a starting template can be generated locally by issuing the following command:

`$ osc -A https://build.openhpc.community`

When prompted for a username and password, enter nothing. Once completed, edit the `.oscrc` file to comment out the unneeded **user** and **pass** credentials. After edit, the lines should look as follows:

```
#user= 
#pass= 
```
With this setup, you can now checkout projects from the OpenHPC OBS instance. The following highlights the command to checkout the OpenHPC:1.3:Factory which forms the basis for the 1.3 release.

`$ osc co OpenHPC:1.3:Factory`
