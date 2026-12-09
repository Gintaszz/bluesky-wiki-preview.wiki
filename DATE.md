# DATE: Set the simulation date and time
Set the UTC date and time of the simulation. Without arguments the current simulation UTC is shown. The date matters for wind data and ADS-B replay.

**Usage:**

    DATE [day, month, year, HH:MM:SS.hh]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
day|int|No|Day of the month
month|int|No|Month
year|int|No|Year
time|txt|No|Time of day as HH:MM:SS.hh

**Example:**

    DATE 21 5 2026 14:30:00
    DATE

The second line replies with `Simulation UTC 2026-05-21 14:30:00`.

[[Back to command reference.|Command Reference]]
