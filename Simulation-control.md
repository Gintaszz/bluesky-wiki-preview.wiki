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

# DT: Dt
Set the time-step for the current simulation.

**Usage:**

    DT dt

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|dt|float|no|The time-step in seconds

# DTMULT: Dt multiplier
Set the simulation rate multiplier for the current simulation. By default this multiplier is equal to one (real-time operation). If set to another value, the simulation will run faster (or slower) than real-time, with a fixed ratio as provided. For example, a multiplier of 2 would cause the simulation to run twice as fast: 60 simulation minutes take 30 actual minutes.

**Usage:**

    DTMULT multiplier

**Arguments:**

|Name|Type|Optional|Description|
|---|---|---|---|
|multiplier|float|no|The rate multiplier.