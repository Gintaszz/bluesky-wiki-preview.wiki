# ADDWPT: Addwpt
Add a waypoint to the (FMS) route of an aircraft. It can be specified using an existing waypoint in the navigation database, or a custom latitude/longitude. Additional options control how the aircraft should fly past this waypoint. FLyturn measn you can specify TURNRAD and TURNSPD as well, which are also set with this command

For more information on editing routes, look at [[this|Editing flight plans]] tutorial.

**Usage:**

    ADDWPT acid, (wpname/lat,lon/FLYBY/FLYOVER/FLYTURN/TAKEOFF/TURNRAD nm/TURNSPD spd),[alt,spd,afterwp]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
|acid|txt|yes|Aircraft id
|wpname|txt|yes|Fix name (navaid or fix)
|lat|float/txt|yes|[[Latitude|Coordinates]]
|lon|float/txt|yes|[[Longitude|Coordinates]]
|FLYBY|txt|no|Make next ADDWPTs for this aircraft insert fly-by waypoints (default)
|FLYOVER|txt|no|Make next ADDWPTs for this aircraft insert fly-over waypoints
|TAKEOFF|txt|no|Insert a take-off waypoint (after runway to maintain runway heading) automatically, optionally add a runway name like: EHAM/RW18R
|alt|float|no|Altitude constraint for this waypoint
|spd|float|no|Speed constraint for this waypoint
|afterwp|txt|no|Insert the new waypoint after waypoint 'afterwp'

**Examples:**

Adding a waypoint by name:

    ADDWPT KL364 WP1

Adding a waypoint by coordinates (lat, lon):

    ADDWPT KL364 42.57 16.47

Adding a waypoint with an altitude and speed constraint by name:

    ADDWPT KL364 WP1 FL100 250

Adding a waypoint with an altitude and speed constraint by coordinates (lat, lon):

    ADDWPT KL364 42.57 16.47 FL100 250

Changing the ADDWPT mode (in this case, to FLYTURN) for all waypoints added after this command is issued:

    ADDWPT KL364 FLYTURN

Specifying the TURNRADIUS or TURNSPEEED for  all waypoints added after this command is issued:

    ADDWPT KL364 TURNSPEED 220

**Related commands:**

|Name|Description
|--------|---------------------------------------------------
|[[AT]]|Command to define commands when happen when an aircraft reaches a certain position/state.
|[[ATALT]]|Command to define commands when an aircraft reaches a certain altitude.
|[[ATDIST]]|Command to define commands when an aircraft reaches a certain distance from a location.
|[[ATSPD]]|Command to define commands when an aircraft reaches a certain speed.





[[Back to command reference.|Command Reference]]