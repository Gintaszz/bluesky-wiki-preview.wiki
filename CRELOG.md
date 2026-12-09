# CRELOG: Create a data logger
Create a new, named data logger. After creation, the logger itself becomes a command with the same syntax as [[CONFLOG]]: use `name ADD` to select variables and `name ON` to start logging. With a `dt` the logger is periodic and writes one line per aircraft every `dt` seconds.

Log files are written to the `output` folder as `NAME_scenarioname_date_time.log`. See [[Data Logging]] for details.

**Usage:**

    CRELOG name, [dt], [header]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
name|txt|Yes|Name of the logger (becomes a new command)
dt|float|No|Logging interval in seconds (periodic logger)
header|string|No|Text written at the top of each log file

**Example:**

    CRELOG MYLOG 1.0 My custom log
    MYLOG ADD traf.id, traf.alt, traf.cas
    MYLOG ON

Resulting file:

    # My custom log
    # simt, id, alt, cas
    0.00000000,KL001,6096.00000000,...

[[Back to command reference.|Command Reference]]
