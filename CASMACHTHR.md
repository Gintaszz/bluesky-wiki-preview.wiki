# CASMACHTHR: CAS/Mach threshold
Changes the threshold at which a velocity value is taken as a Mach number instead of CAS [kts]. 

**Usage:**

    CASMACHTHR threshold

**Arguments 1:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
threshold| int   | yes |The value under which a velocity value is taken as a Mach number instead of CAS in kts.|

**Example:**

    CASMACHTHR 3
    SPD KL001 2
    SPD KL001 250

After `CASMACHTHR 3`, any speed value below 3 is taken as a Mach number and any value above 3 as CAS in knots. So the second line sets Mach 2 (the performance model will limit this to what the aircraft can fly), and the third line 250 kts. The default threshold is 2.

[[Back to command reference.|Command Reference]]