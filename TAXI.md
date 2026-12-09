# TAXI: Ground and low-altitude traffic
By default aircraft that descend below 1500 ft inside a deletion [[AREA]] are deleted automatically. TAXI ON keeps them, optionally down to a given altitude.

**Usage:**

    TAXI ON/OFF, [alt]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
flag|[[ON/OFF|Booleans]]|Yes|
alt|[[Altitude]]|No|Altitude below which aircraft are deleted

**Example:**

    TAXI ON 500

[[Back to command reference.|Command Reference]]
