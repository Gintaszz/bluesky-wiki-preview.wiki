# ADDWPT: Addwpt
Add a waypoint to the (FMS) route of an aircraft. It can be specified using an existing waypoint in the navigation database, or a custom latitude/longitude. Additional options control how the aircraft should fly past this waypoint.

For more information on editing routes, look at [[this|Editing flight plans]] tutorial.

**Usage:**

    ADDWPT acid, (wpname/lat,lon/FLYBY/FLYOVER),[alt,spd,afterwp]

**Arguments:**

|Name|Type|Optional|Description
|--------|------|---|---------------------------------------------------
|acid|txt|no|Aircraft id
|wpname|txt|no|Waypoint name
|lat|float/txt|no|Latitude
|lon|float/txt|no|Longitude
|FLYBY|txt|yes|Make this a fly-by waypoint
|FLYOVER|txt|yes|Make this a fly-over waypoint
|alt|float|yes|Altitude constraint for this waypoint
|spd|float|yes|Speed constraint for this waypoint
|afterwp|txt|yes|Insert the new waypoint after waypoint 'afterwp'

[[Back to command reference.|Command Reference]]