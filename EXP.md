# EXP: Define the experiment area
Define an experiment area (area of interest) by name or as a box. Without arguments the current state is shown.

**Usage:**

    EXP shapename/OFF
    EXP lat, lon, lat, lon, [top, bottom]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
shapename/OFF|txt|Yes|Name of an existing shape, or OFF
lat,lon,lat,lon|[[Coordinates]]|Yes|Corners of a box
top,bottom|[[Altitude]]|No|Vertical limits

**Example:**

    BOX EXPAREA 51.8 1.8 53.2 4.2
    EXP EXPAREA
    EXP

Loggers such as [[CONFLOG]] and [[FLSTLOG]] use the experiment area. See also [[AREA]].

[[Back to command reference.|Command Reference]]
