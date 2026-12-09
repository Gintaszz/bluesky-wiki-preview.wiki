# FIXDT: Set fixed timestep
NOTE: This functionality is only used in the pygame version of BlueSky!
Enable/disable a fixed timestep for the simulation. You can optionally set an end time.

**Usage:**

    FIXDT ON/OFF,[t_end]

**Arguments:**

|Name|Type|Required|Description|
|---|---|---|---|
|ON/OFF|bool|yes|Toggle Fixdt on or off
|t_end|float|no|Optional end time for fixdt

**Example:**

    FIXDT ON 01:00:00

> **Known issue (BlueSky 1.1.x):** FIXDT is a legacy command for TMX compatibility and currently gives the error `'Simulation' object has no attribute 'ff'`. Use [[FF]] and [[DTMULT]] instead.

[[Back to command reference.|Command Reference]]