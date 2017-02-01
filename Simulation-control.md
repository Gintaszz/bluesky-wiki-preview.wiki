Command documentation for all simulation control commands.

# OP: Operate
Start or restart the simulation.

**Usage:**

    OP

# HOLD: Hold
Pause the current simulation

**Usage:**

    HOLD

# FF: Fast-time
Run the simulation in fast-time. If a time interval is passed with FF then the simulation resumes real-time operation after this interval.

**Usage:**

    FF [delta_t]

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|delta_t|float|yes|Time interval (simulation time) in seconds.

# IC: Initial Condition
Load a new initial condition, or re-load the current initial condition. When called without arguments a file dialog is shown. When called as:

    IC IC

the current initial condition is re-started.

**Usage:**

    IC [IC/filename]

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|IC|string|yes|'IC IC' reloads the current initial condition.
|filename|string|yes|Load the initial condition in file 'filename'

# SAVEIC: Save initial condition
Save the current state of the simulator in an initial condition file.

**Usage:**

    SAVEIC filename

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|filename|string|yes|Save to the initial condition file 'filename'

# BENCHMARK: run benchmark
Load a new initial condition, and time it to benchmark BlueSky. When no file is given the current initial condition is re-started and used as a benchmark. By default, the benchmark is run for 300 seconds. Optionally a different duration can be passed.

**Usage:**

    BENCHMARK [filename,duration]

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|filename|string|yes|Load the initial condition in file 'filename'
|duration|float|yes|Set the duration of the benchmark

# TIME: Set clock time
By default, the clock time in the simulation is the same as the simulation time. With this command an offset can be introduced.

**Usage:**

    TIME time

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|time|string|no|The time in hours:minutes:seconds

# DT: Dt
Set the time-step for the current simulation.

**Usage:**

    DT dt

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|dt|float|no|The time-step in seconds

# FIXDT: Set fixed timestep
NOTE: This functionality is only used in the pygame version of BlueSky!
Enable/disable a fixed timestep for the simulation. You can optionally set an end time.

**Usage:**

    FIXDT ON/OFF,[t_end]

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|ON/OFF|bool|no|Toggle Fixdt on or off
|t_end|float|yes|Optional end time for fixdt

# DTMULT: Dt multiplier
Set the simulation rate multiplier for the current simulation. By default this multiplier is equal to one (real-time operation). If set to another value, the simulation will run faster (or slower) than real-time, with a fixed ratio as provided. For example, a multiplier of 2 would cause the simulation to run twice as fast: 60 simulation minutes take 30 actual minutes.

**Usage:**

    DTMULT multiplier

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|multiplier|float|no|The rate multiplier.

# ADDNODES: Add nodes
Increase the number of running simulation nodes. Can be used to start simultaneous batch operated scenarios.

**Usage:**

    ADDNODES number

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|number|int|no|The number of nodes to be added

# SCEN: Scenario name
Set a scenario name for the current scenario. By default, the base of the filename of the initial condition file is used as scenario name. This command overrides that name. SCEN is mostly used for batch operation. See for instance [[this|Batch files]] tutorial.

**Usage:**

    SCEN scenname

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|scenname|string|no|Name for the scenario

# BATCH: Batch operation
Start a batch simulation from a batch file. For an example of a batch scenario file look at [[this|Batch files]] tutorial.

**Usage:**

    BATCH filename

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|filename|string|no|Name of the batch file

# PCALL: Process call
Import scenario commands from a different scenario file. By default, the timestamps in the imported file are used as absolute time references. An optional REL flag causes the timestamps to be interpreted as relative to the timestamp of the PCALL command itself.

**Usage:**

    PCALL filename [REL/ABS]

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|filename|string|no|Name of the scenario data file
|REL/ABS|string|yes|Enable relative or absolute (the default) timestamps

# QUIT: Quit
Immediately exit BlueSky.

# RESET: Reset
Reset the simulation. Removes all traffic and other defined objects, resets the simulation time and timestep.