# ENG: Change engine type
Change to a different engine type. When engine_id is empty, it will show the available engine types related to the aircraft.

**Usage:**

    ENG acid,[engine_id]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft id]]
engine_id|txt|No|Engine type [1]

[1] Engine types available are related to the aircraft type

Engine changes are only supported by the Legacy and BADA performance models (see [[PERF]]). With the default OpenAP model you get the message *The currently selected performance model doesn't support engine changes*.

**Example:**

    PERF LEGACY
    CRE KL001 B738 52.3 4.7 90 FL200 280
    ENG KL001
    ENG KL001 CFM56-7B27

The third line lists the available engines for this aircraft (CFM56-7B24, CFM56-7B27), the fourth selects one.

[[Back to command reference.|Command Reference]]
