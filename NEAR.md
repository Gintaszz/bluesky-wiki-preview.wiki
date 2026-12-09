# NEAR: Set a reference position
Set the reference position and then execute a command. Waypoint names are not unique worldwide; BlueSky picks the one closest to the reference position. In the GUI the reference position is the centre of the screen, so NEAR is mainly useful in scenario files and from external clients.

**Usage:**

    NEAR lat, lon, cmdline

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
lat,lon|[[Coordinates]]|Yes|Reference position
cmdline|string|Yes|Command to execute

**Example:**

    NEAR 52.3 4.8 ADDWPT KL001 SPY

[[Back to command reference.|Command Reference]]
