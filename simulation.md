# The simulation object
The simulation object keeps track of the simulation state, and manages its timing.

## Simulation members:

|Name|Unit|Description
|----|-----|-----------------
state|  -  |The current simulation state.
simt | sec |Simulation time
simdt| sec |Simulation timestep
dtmult| -  |Simulation timestep multiplier: run sim at n x speed
simtclock|sec|Simulated clock time
ffmode|bool|Flag indicating running at fixed rate or fast time
