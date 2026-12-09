# GROUP: Define a group of aircraft
Add aircraft to a named group. A group can then be used anywhere an aircraft ID is expected, so one command applies to all its members. The group is created if it does not exist yet.

* `GROUP` without arguments lists all groups.
* `GROUP name` lists the aircraft in that group.
* `GROUP name areaname` adds all aircraft that are inside the area (see [[BOX]], [[CIRCLE]], [[POLY]]).

**Usage:**

    GROUP [groupname, (areaname OR acid, acid, ...)]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
groupname|txt|No|Name of the group
areaname/acid|txt|No|Name of an area, or one or more [[Aircraft ID]]s

**Example:**

    GROUP ARRIVALS KL001 KL002
    GROUP ARRIVALS
    ALT ARRIVALS FL100

The second line lists the members (KL001, KL002); the third sends both aircraft to FL100. Note that the group name goes where the aircraft ID goes (`ALT ARRIVALS FL100`); unlike aircraft IDs, a group name cannot be put first (`ARRIVALS ALT FL100` does not work).

See also: [[UNGROUP]].

[[Back to command reference.|Command Reference]]
