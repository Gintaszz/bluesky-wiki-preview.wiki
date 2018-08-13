This page outlines the commands used for simulation control.

# Initial Condition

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

opens the scenario file with the indicated name - _TEST.scn_. This command is case sensitive, _test_ is not the same as _TEST_. If another simulation was running prior to **IC** command, it will be reset. 

    IC 

followed by _Enter_ opens the _scenario_ folder, where you can select a scenario file. 

You can also run **IC** command from the Simulation Controls ([[The BlueSky Interface]]), which allows to open the _scenario_ folder. 

You can read more about scenario files at [[Scenario Files]].

# Pause Simulation

    HOLD 

pauses the running simulation. This command can be also run from the Simulation Controls ([[The BlueSky Interface]]). 

# Run Simulation

    OP 

starts/continues the simulation after it has been paused. This command can be also run from the Simulation Controls ([[The BlueSky Interface]]). 

# Fast Forward Simulation

    FF [timeinsec]

fast forwards the simulation. You can observe it on the Simulation State panel ([[The BlueSky Interface]]). If the command is given an argument

    FF 10 

the simulation is fast forwarded by 10 seconds. When command is given without an argument

    FF

the simulation is fast forwarded by the maximum time interval possible for the simulation.  

# Stop Simulation

    QUIT

stops the simulation and closes the BlueSky window. 

# Save Current Simulation 

    SAVEIC [filename]

saves a current traffic situation into a scenario file under 'filename' into the _scenario_ folder. 

**Note**: After all traffic commands are entered and the simulation needs to be stopped, it is important to stop the simulation with **QUIT** command or by selecting a different scenario file. If the BlueSky simulation window is simply closed, the scenario file might not be properly saved.   

# Reset Simulation

    RESET 

resets the simulation.

# Set Clock Time

    TIME RUN(default)/HH:MM:SS.hh/REAL/UTC 

sets the clock time, denoted **UTC** on the Simulation State panel ([[The BlueSky Interface]]). 

    TIME RUN 

sets the clock time equal to the simulation time, denoted **t** on the Simulation State panel ([[The BlueSky Interface]]).

    TIME 22:22:22 

sets the clock time equal to 22 hours, 22 minutes, and 22 seconds.

    TIME REAL 

sets the clock time equal to the time on your computer.

    TIME UTC 

sets the clock time equal to the UTC time. 