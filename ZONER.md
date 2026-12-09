# ZONER: Horizontal protected zone
Set the radius of the horizontal protected zone (the horizontal separation minimum) in nautical miles. Without arguments the current default is shown. The default is 5 NM.

Synonyms: PZR, PZRADIUS, RPZ

**Usage:**

    ZONER [radius], [acid]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
radius|float|No|Radius [NM]
acid|txt|No|[[Aircraft ID]], several IDs or a [[GROUP]]. Without it the default for all aircraft is changed

**Example:**

    ZONER 3
    ZONER 2.5 KL001

See also: [[ZONEDH]], [[SHOWPZ]].

[[Back to command reference.|Command Reference]]
