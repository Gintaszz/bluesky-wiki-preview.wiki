# FTRINTENT: FTR intent criterion
Select how the FTR resume-navigation method ([[RESNAV]] FTR) obtains the intruder's intended velocity for its second (intent-based) criterion.

* **ASSUMED** (default): the velocity the intruder flew when the conflict was first detected; no intent sharing needed.
* **DECLARED**: read the intruder's autopilot (perfect intent sharing).
* **OFF**: skip the second criterion.

**Usage:**

    FTRINTENT [mode]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
mode|txt|No|OFF, ASSUMED or DECLARED

**Example:**

    FTRINTENT DECLARED

[[Back to command reference.|Command Reference]]
