# POLYLINE: Draw a multi-segment line
Draw a named line with several segments on the radar screen, for example to show a route or a boundary. Delete it with `DEL name`.

Synonyms: LINES, POLYLINES

**Usage:**

    POLYLINE name, lat, lon, lat, lon, ...

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
name|txt|Yes|Name of the line
lat,lon,...|[[Coordinates]]|Yes|Two or more points

**Example:**

    POLYLINE MYROUTE 52.3 4.7 52.0 5.0 51.8 4.5

See also: [[LINE]], [[COLOUR]].

[[Back to command reference.|Command Reference]]
