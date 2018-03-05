# WIND: wind
Define wind at a specified position (and optionally at altitude). The result are wind speed [kts] and direction [deg].

**Usage:**

    WIND lat,lon,alt/*,dir,spd,[alt,dir,spd,alt,...]

**Arguments:**
At one positions different wind vectors can be defined at different altitudes, will be interpolated with inverse distance

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
lat|float|Yes|[[Latitude|Coordinates]]
lon|float|Yes|[[Longitude|Coordinates]]
alt|float/txt|Yes|* means all altidues[Altitude]]
dir|float/txt|Yes|Wind direction[[float]]
spd|float/txt|Yes|Wind speeds[[Speed]

[[Back to command reference.|Command Reference]]
