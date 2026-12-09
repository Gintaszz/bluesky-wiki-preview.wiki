# WIND: Define wind
Define a wind vector (or a profile) at a specified position (and optionally at altitude). At one lat/lon position different wind vectors can be defined at different altitudes, will be interpolated with the inverse distance

**Usage:**

    WIND lat,lon,alt/*,dir,spd,[alt,dir,spd,alt,...]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
lat|float|Yes|[[Latitude|Coordinates]]
lon|float|Yes|[[Longitude|Coordinates]]
alt|float/txt|Yes|* means all altitudes[Altitude]]
dir|float/txt|Yes|Wind direction in degrees
spd|float/txt|Yes|Wind speeds[[Speed]

**Example:**

    WIND 52 4 270 40
    WIND 52 4 FL100 250 20 FL300 280 60

[[Back to command reference.|Command Reference]]
