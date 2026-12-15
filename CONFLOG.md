# CONFLOG: Conflict logger
Built-in logger that counts conflicts inside the experiment area. Each time new conflicts are detected in which at least one aircraft is inside the area, a line with the simulation time and the *cumulative* number of conflicts so far is written.

CONFLOG only works when an area is defined with [[EXP]] or [[AREA]] (if only AREA is set, it is also used as experiment area). Setting an area starts CONFLOG automatically, so `CONFLOG ON` is only needed to start a new file. The file is written to the `output` folder. See [[CRELOG]], [[Data Logging]] and the [[Areas and data logging]] tutorial.

**Usage:**

    CONFLOG ON/OFF

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
ON/OFF|[[ON/OFF|Booleans]]|No|Switch logging; without arguments the current state is shown

**Example:**

    BOX EXPAREA 51.8 1.8 53.2 4.2
    EXP EXPAREA
    CONFLOG ON

Resulting file (after the header):

    # simt
    1.00000000,28
    11.00000000,34
    21.00000000,41

[[Back to command reference.|Command Reference]]
