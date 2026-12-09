# CRUISESPD: Set the cruise speed
Set the speed the autopilot returns to after the aircraft leaves a turn (for example after a waypoint with a turn-speed constraint).

**Usage:**

    CRUISESPD acid, spd

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|[[Aircraft ID]]
spd|[[Speed]]|Yes|Cruise speed as CAS [kts] or Mach

**Example:**

    CRUISESPD KL001 250
    CRUISESPD KL001 0.78

[[Back to command reference.|Command Reference]]
