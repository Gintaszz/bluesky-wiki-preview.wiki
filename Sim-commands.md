This page outlines the commands used for simulation control.

# Initial condition

    IC [IC/filename]

allows to specify the initial conditions of the simulation by opening a scenario file. A scenario file has extension .scn and examples of scenario files can be found in folder _scenario_. 

A scenario file can be opened in 3 ways:
* IC IC
* IC scenario_file (for instance TEST.scn)
* IC followed by _Enter_

Each command is discussed in a detail below.

    IC IC 

reopens the last used scenario file. This resets the simulation by deleting the current simulation and starting the scenario from the beginning.

    IC TEST

opens the scenario file with the indicated name - _TEST.scn_. This command is case sensitive, _test_ is not the same as _TEST_. If another simulation was running prior to _IC_ command, it will be reset. 

    IC 

followed by _Enter_ opens the _scenario_ folder, where you can select a scenario file. 
