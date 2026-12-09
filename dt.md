# DT: Simulation time step
Set the base time step of the simulation in seconds. Without arguments, the base time step and the update intervals of the other modules (performance, conflict detection, areas, ...) are shown. Module intervals that are not an integer multiple of the new base step are adjusted automatically.

**Usage:**

    DT [dt]
    DT target, dt

**Arguments:**

|Name|Type|Required|Description|
|---|---|---|---|
|dt|float|no|The time step in seconds (default 0.05)
|target|txt|no|Change the update interval of one module instead of the base step (use a name from the list shown by `DT`, e.g. `AREA`)

**Example:**

    DT 0.1
    DT AREA 0.5

> **Known issue (BlueSky 1.1.x):** command arguments are converted to upper case, so `DT target, dt` only works for modules whose name is in capitals (such as AREA); for example `DT performance 0.5` gives `Timer PERFORMANCE not found`.

See also: [[DTMULT]], [[FF]].

[[Back to command reference.|Command Reference]]
