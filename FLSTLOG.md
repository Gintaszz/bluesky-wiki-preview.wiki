# FLSTLOG: Flight statistics logger
Built-in logger that writes flight statistics for each aircraft when it leaves the experiment area: for example the time spent inside the area, the distance flown and the work done.

FLSTLOG only works when an area is defined with [[EXP]] or [[AREA]]. Setting an area starts FLSTLOG automatically, so `FLSTLOG ON` is only needed to start a new file. The line for an aircraft is written when it leaves the experiment area (or the deletion area, if no experiment area is set), not when it is deleted. The file is written to the `output` folder. See [[CRELOG]], [[Data Logging]] and the [[Areas and data logging]] tutorial.

**Known issue:** the header of the file lists 22 columns, but only 18 are written: the origin and destination columns are missing, and the last two columns are vertical speed and heading, in that order. The [[Areas and data logging]] tutorial has a table of the columns that are actually written.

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
