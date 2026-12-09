# GETWIND: Get the wind at a position
Get wind at a specified position (and optionally at altitude). The result are wind speed [kts] and direction [deg].

**Usage:**

    GETWIND lat,lon,[alt]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
lat|float|Yes|[[Latitude|Coordinates]]
lon|float|Yes|[[Longitude|Coordinates]]
alt|float/txt|No|[[Altitude|Altitude]]

**Example:**

    WIND 52 4 270 40
    GETWIND 52 4

[[Back to command reference.|Command Reference]]
