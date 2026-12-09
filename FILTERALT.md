# FILTERALT: Altitude filter
Only display aircraft within an altitude range. Without arguments the current range is shown. This is a GUI command.

**Usage:**

    FILTERALT ON/OFF, [bottom], [top]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
flag|[[ON/OFF|Booleans]]|No|Switch the filter
bottom|[[Altitude]]|No|Lowest visible altitude
top|[[Altitude]]|No|Highest visible altitude

**Example:**

    FILTERALT ON FL100 FL300
    FILTERALT OFF

[[Back to command reference.|Command Reference]]
