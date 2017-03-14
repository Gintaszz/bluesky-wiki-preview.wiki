# CRE: Cre
Create an aircraft at specified coordinates

**Usage:**

    CRE acid,type,lat,lon,hdg,alt,spd

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|yes|Unique aircraft callsign [1]
type|txt|yes| ICAO aircraft type designator [[List](https://en.wikipedia.org/wiki/List_of_ICAO_aircraft_type_designators)]
lat|float|yes| Lateral position [deg]
lon|float|yes| Longitudinal position [deg]
hdg|float|yes| Heading [deg]
alt|float|yes| Altitude [ft]
spd|float|yes| Aircraft speed [2]

[1] If an asterisk (*) is given as acid, automatic aircraft callsigns are assigned, starting with the well-known value of KL204 and counting onwards: KL205, KL206, KL207...

[2] Speed can be given as Calibrated Airspeed [kts] or Mach number [-]

[[Back to command reference.|Command Reference]]
