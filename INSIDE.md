# INSIDE: Set a reference area
Set the reference area and then execute a command. Commands that act on 'the current view', such as [[MCRE]], use this area. The GUI sets it automatically to the visible part of the map.

**Usage:**

    INSIDE lat0, lon0, lat1, lon1, cmdline
    INSIDE areaname, cmdline

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
lat0,lon0,lat1,lon1|[[Coordinates]]|Yes|Corners of a box
areaname|txt|Yes|Alternatively, name of an existing area
cmdline|string|Yes|Command to execute

**Example:**

    INSIDE 51 3 53 6 MCRE 20

[[Back to command reference.|Command Reference]]
