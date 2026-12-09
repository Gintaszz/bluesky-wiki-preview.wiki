# ADDWAYPOINTS: Add multiple waypoints at once
Add a series of waypoints, each given as a latitude/longitude position with constraints, to the route of an aircraft in a single command. Every waypoint takes exactly six values.

**Usage:**

    ADDWAYPOINTS acid, lat1,lon1,alt1,spd1,type1,turn1, lat2,lon2,alt2,spd2,type2,turn2, ...

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft ID]]
lat_i,lon_i|float|Yes|Position of waypoint *i* in degrees
alt_i|[[Altitude]]|Yes|Altitude constraint (leave empty for none)
spd_i|[[Speed]]|Yes|Speed constraint (leave empty for none)
type_i|txt|Yes|Turn type: FLYBY, FLYOVER, FLYTURN, TURNSPD or TURNRAD
turn_i|float|Yes|Turn speed [kts] or turn radius [nm] for TURNSPD/TURNRAD; 0 otherwise

> **Known issue (BlueSky 1.1.x):** the implementation checks that the number of values is a multiple of 6 but then splits the list in groups of 5, so the command currently fails. Until this is fixed, use one [[ADDWPT]] per waypoint (see [[ADDWPTMODE]] for turn types).

[[Back to command reference.|Command Reference]]
