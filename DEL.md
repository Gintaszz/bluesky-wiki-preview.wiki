# DEL: Delete an aircraft, area or wind
The DEL command is used to delete objects while running Bluesky. The function needs one argument, which can be three different kinds of references:

**acid**

If the argument is equal to an aircraft callsign, the aircraft is removed from the simulation.

**WIND**

If the argument is the text "WIND", then wind is removed from the simulation.

**shape**

If the argument is the name of one of the area shapes defined, then the area is removed from the simulation.
 

Synonyms: DELETE

**Usage:**

    DEL acid/WIND/shape

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
|object|txt|yes| [[Object name |aircraft ID]]

> **Known issue (BlueSky 1.1.x):** the built-in help lists `DEL ALL`, but this option is not implemented and does nothing. To remove all aircraft, use [[RESET]], or put the aircraft in a [[GROUP]] and delete the group members.

**Example:**

    DEL KL002
    DEL WIND

[[Back to command reference.|Command Reference]]
