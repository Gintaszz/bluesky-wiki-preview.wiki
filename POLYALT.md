# POLYALT: Define a 3D polygon-shaped area
Draw a random polygon with altitude constraints on the radar display with a user defined name. This polygon can be made into an area of interest using the [[AREA]] command. 

**Usage:**

    POLYALT name,top,bottom,lat,lon,lat,lon, ...

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
name| txt | yes |  name of the polygon |
top|   float  | no   | [[altitude]] of the top of box |
bottom| float | no   | [[altitude]] of the bottom of box |
lat1|  float   | yes  | [[latitude|Coordinates]] of first corner of polygon |
lon1|  float   | yes  | [[longitude|Coordinates]] of first corner of polygon |
lat2|  float   | yes  | [[latitude|Coordinates]] of second corner of polygon |
lon2|  float   | yes  | [[longitude|Coordinates]] of second corner of polygon |


**Example:**

    POLYALT MYPOLY3D FL300 FL100 52 4 52.5 4.5 52 5

[[Back to command reference.|Command Reference]]
