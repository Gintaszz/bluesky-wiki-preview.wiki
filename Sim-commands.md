This page outlines the commands used for simulation control.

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