# ZONEDH: Vertical protected zone
Set the vertical separation minimum, i.e. half of the height of the protected zone, in feet. Without arguments the current default is shown. The default is 1000 ft.

Synonyms: DHPZ, PZDH, PZHEIGHT

**Usage:**

    ZONEDH [height], [acid]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
height|float|No|Half height of the protected zone [ft]
acid|txt|No|[[Aircraft ID]], several IDs or a [[GROUP]]. Without it the default for all aircraft is changed

**Example:**

    ZONEDH 500

> **Known issue (BlueSky 1.1.x):** `ZONEDH` without arguments gives an error instead of showing the current value.

See also: [[ZONER]].

[[Back to command reference.|Command Reference]]
