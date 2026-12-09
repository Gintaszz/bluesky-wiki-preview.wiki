# PRIORULES: Priority rules for resolution
Switch priority (right-of-way) rules for conflict resolution on or off. Only works when a resolution method that supports priority is selected with [[RESO]].

**Usage:**

    PRIORULES ON/OFF, [priocode]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
flag|[[ON/OFF|Booleans]]|No|Switch priority rules
priocode|txt|No|Priority scheme, depends on the resolution method

**Example:**

    RESO MVP
    PRIORULES ON FF1

[[Back to command reference.|Command Reference]]
