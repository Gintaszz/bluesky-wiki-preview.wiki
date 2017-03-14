# CIRCLE: Circle
Draw a circle shaped area on the radar display with a user defined name. This circle can be made into an area of interest using the [[AREA]] command.

**Usage:**

    CIRCLE name,lat,lon,radius,[top,bottom]

**Arguments:**

|Name|Type|Required|Description|
|--------|------|---|---------------------------------------------------
name| txt | yes | name of the box  |
lat| float| yes | latitude of circle center [deg] |
lon| float| yes | longitude of circle center [deg]|
radius| float | yes | radius of circle [nm] |
top| float    | no | altitude of top of circle [ft]|
bottom| float | no | altitude of bottom of circle [ft]|

For more information on how latitudes and longitudes can be entered, see [[Coordinates]].

[[Back to command reference.|Command Reference]]