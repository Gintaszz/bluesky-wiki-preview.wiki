# AT: At waypoint add a alt/speed VNAV constraint or add a command to the stack to be issued when passing
Edit, delete or show speed or altitude constraints at a waypoint in the route. It can also be used to make a list of command lines to be issued when the waypoint in the flight plan is passed by the aircraft before the AT.

**Usage:**

    acid AT wpname [DEL] SPD/ALT/DO/STACK [spd/alt/command]

**Arguments 1: Show spd/alt constraints at a waypoint**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft id]]
wpname|txt|Yes|Waypoint name

**Arguments 2: Edit spd/alt constraints at a waypoint**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft id]]
wpname|txt|Yes|Waypoint name
contraint type|SPD/ALT|Yes|Edit speed, altitude or both contraints
spd/alt|float|Yes|Aircraft [[Speed]], [[altitude]] or both of them

**Arguments 3: Delete spd/alt constraints & Stack commands at a waypoint**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft id]]
wpname|txt|Yes|Waypoint name
DEL|DEL|Yes|Delete constraint
contraint type|SPD/ALT/STACK|Yes|Delete speed, altitude or both contraints

**Arguments 4: Add command lines to the stack at this waypoint, these will be executed when passing this waypoint**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft id]]
wpname|txt|Yes|Waypoint name
DO/STACK|DO/STACK|Yes|Indicate a command will be stacked
cmdline|txt|Yes|The command line, if the first argument type is an a/c id and this is not given, then the ownship (acid) will be inserted

**Example:**

    ADDWPT KL001 SPY
    ADDWPT KL001 PAM
    ADDWPT KL001 EHAM
    KL001 AT PAM ALT FL100
    KL001 AT PAM SPD 250
    KL001 AT PAM DO ECHO HELLO WORLD
    KL001 AT PAM DO KL002 HDG 180
    KL001 AT PAM
    KL001 AT PAM DEL SPD

|Line|Effect
|---|---
|`KL001 AT PAM ALT FL100`|At PAM the altitude will be FL100 (depending on other constraints, the aircraft descends as late as possible and climbs as soon as possible along the route)
|`KL001 AT PAM SPD 250`|At PAM the speed will be 250 kts
|`KL001 AT PAM DO ECHO HELLO WORLD`|"ECHO HELLO WORLD" is issued when KL001 passes PAM. `STACK` can be used instead of `DO`
|`KL001 AT PAM DO KL002 HDG 180`|"KL002 HDG 180" is issued when KL001 passes PAM: one aircraft can trigger commands for another
|`KL001 AT PAM`|Shows everything entered at this waypoint
|`KL001 AT PAM DEL SPD`|Removes the speed constraint again

> **Known issue (BlueSky 1.1.x):** the combined form `KL001 AT PAM FL100/250` (altitude and speed in one go) stores a wrong altitude. Use separate ALT and SPD lines instead.

See also: [[ADDWPT]], [[ORIG]], [[DEST]], [[LNAV]], [[VNAV]] for route editing features, and [[ATALT]], [[ATSPD]], [[ATDIST]] and [[DELAY]] for other conditional commands.

[[Back to command reference.|Command Reference]]
