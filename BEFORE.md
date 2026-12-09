# BEFORE: Insert a waypoint before another waypoint
Add a waypoint to the route of an aircraft, directly *before* a waypoint that is already in the route. This is the counterpart of [[AFTER]]. The keyword ADDWPT is part of the syntax.

**Usage:**

    BEFORE acid, wpinroute ADDWPT (wpname/lat,lon), [alt], [spd]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft ID]]
wpinroute|txt|Yes|Name of a waypoint that is already in the route
ADDWPT|keyword|Yes|The literal word ADDWPT
wpname/lat,lon|txt/[[Coordinates]]|Yes|Waypoint, navaid or airport name, or a lat,lon position
alt|[[Altitude]]|No|Altitude constraint at the new waypoint
spd|[[Speed]]|No|Speed constraint (CAS or Mach) at the new waypoint

**Example:**

    ADDWPT KL001 SPY
    ADDWPT KL001 EHAM
    BEFORE KL001 EHAM ADDWPT PAM FL100 220
    LISTRTE KL001

After these commands the route is SPY - PAM - EHAM.

See also: [[ADDWPT]], [[AFTER]], [[LISTRTE]], [[DELWPT]].

[[Back to command reference.|Command Reference]]
