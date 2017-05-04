OpenHPC utilizes the Open Build Service (https://build.openhpc.community) for packaging and distribution. OBS provides a command line interface (`osc`) that maintainers and developers may find useful. SLES users will find the osc package in the SDK repository, and CentOS users can install it thusly:

`# yum install http://download.opensuse.org/repositories/openSUSE:/Tools/CentOS_7/noarch/osc-0.157.2-205.1.noarch.rpm`

With `osc` installed, anyone may checkout the OpenHPC OBS repository with no additional credentials required. First, configure the `.oscrc` file:

`$ osc -A https://build.openhpc.community`

When prompted for a username and password, enter nothing. Then remove those parameters from the `.oscrc` file:

`$ sed -i -e 's/^user =/#user =/' .oscrc`

`$ sed -i -e 's/^pass =/#pass =/' .oscrc`

Now checkout the repository:

`$ osc co OpenHPC:1.3:Factory`
