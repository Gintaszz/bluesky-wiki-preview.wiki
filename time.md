# TIME: Set clock time
Set the simulated clock (UTC) time. By default the simulation clock starts at 00:00:00 on today's date. Without arguments the current simulation UTC is shown.

**Usage:**

    TIME [RUN/UTC/REAL/HH:MM:SS.hh]

**Arguments:**

|Name|Type|Required|Description|
|---|---|---|---|
|RUN|keyword|no|Start the clock at 00:00:00 of today (default)
|UTC|keyword|no|Set the clock to the current real UTC time
|REAL|keyword|no|Set the clock to the current local (wall-clock) time
|HH:MM:SS.hh|string|no|Set the clock to this time

> **Note:** setting a time with `TIME HH:MM:SS` also resets the date (to 1900-01-01). To set both date and time, use [[DATE]], e.g. `DATE 21 5 2026 12:00:00`.

**Example:**

    TIME UTC

[[Back to command reference.|Command Reference]]
