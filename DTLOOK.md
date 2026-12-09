# DTLOOK: Conflict detection lookahead time
Set lookahead time in seconds for conflict detection.

When conflict detection is performed, the positions and velocities of all aircraft are linearly extrapolated _dtlook_ seconds into the future. If any intrusion is predicted within the lookahead time, a conflict is raised.

The standard value of _dtlook_ is 300 seconds.

If no value of _dtlook_ is provided, the current _dtlook_ setting will be displayed in the command window.

**Usage:**

    DTLOOK [time], [acid]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
time|[[Time|Entertime]]|no|Lookahead time for conflict detection, in [hh:mm:]sec
acid|txt|no|[[Aircraft ID]], several IDs or a [[GROUP]]. Without it the default for all aircraft is changed

**Example:**

    DTLOOK 120
    DTLOOK 60 KL001

[[Back to command reference.|Command Reference]]
