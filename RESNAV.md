# RESNAV: Resume navigation method
Select how aircraft decide that a conflict is over and they can resume their own navigation after a resolution. Without arguments the current and available methods are shown. Selecting a resolution method with [[RESO]] also selects PASTCPA.

* **PASTCPA**: resume when the aircraft have passed their closest point of approach (default).
* **FTR**: resume only when it is safe to fly the original track; see [[FTRINTENT]].
* **OFF**: no resume logic.

**Usage:**

    RESNAV [method]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
method|txt|No|OFF, PASTCPA or FTR

**Example:**

    RESO MVP
    RESNAV FTR

[[Back to command reference.|Command Reference]]
