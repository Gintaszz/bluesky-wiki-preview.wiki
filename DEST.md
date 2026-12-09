# DEST: Set the destination
Set destination airport of aircraft.

**Usage:**

    DEST acid, latlon/airport, [spd]

**Arguments 1:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|text|yes|[[Aircraft id]]
lat|float/txt|yes|[[Latitude [deg]|Coordinates]]
lon|float/txt|yes|[[Longitude [deg]|Coordinates]]

**Arguments 2:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|text|yes|[[Aircraft id]]
airport|txt|yes|4 letters of airport ICAO code
spd|[[Speed]]|no|Speed constraint at the destination (CAS or Mach)

**Example:**

    DEST KL001 EHAM
    DEST KL001 EHAM 250

[[Back to command reference.|Command Reference]]