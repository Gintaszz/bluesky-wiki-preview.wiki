# FLSTLOG: Flight statistics logger
Built-in logger that writes flight statistics for each aircraft when it leaves the experiment area: for example the time spent inside the area, the distance flown and the work done.

FLSTLOG only works when an area is defined with [[EXP]] or [[AREA]]. The file is written to the `output` folder; the header of the file lists all columns and their units. See [[CRELOG]] and [[Data Logging]].

**Usage:**

    FLSTLOG ON/OFF

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
ON/OFF|[[ON/OFF|Booleans]]|No|Switch logging; without arguments the current state is shown

**Example:**

    BOX EXPAREA 51.8 1.8 53.2 4.2
    AREA EXPAREA
    FLSTLOG ON

[[Back to command reference.|Command Reference]]
