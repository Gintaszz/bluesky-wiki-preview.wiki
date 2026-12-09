# COLOUR
Set colour of an aircraft or other graphical object like an area, polyline, line, etc.

Synonyms: COL, COLOR

**Usage:**

    COLOUR acid/shapeid, named colour or R,G,B in scale 0-255

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid/id|txt|Yes|[[Aircraft id]] or Shape id
colour|namedcolour/R,G,B|No|Named colour (RED, YELLOW, BLUE etc.) or R,G,B on scale 0-255

**Example:**

    COLOUR KL001 RED
    BOX FIRBOX 52 4 53 5
    COLOUR FIRBOX 255,126,0

[[Back to command reference.|Command Reference]]
