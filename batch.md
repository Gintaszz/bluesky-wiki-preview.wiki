# BATCH: Batch operation
Start a batch simulation from a batch file. A batch file is a scenario file with several scenarios: each starts with [[SCEN]] and ends with `HOLD`. The scenarios are run in parallel, each in its own simulation process, with at most one process per CPU core. See the [[Batch and headless runs]] tutorial for an example.

**Usage:**

    BATCH filename

**Arguments:**

|Name|Type|Required|Description|
|---|---|---|---|
|filename|string|yes|Name of the batch file.

[[Back to command reference.|Command Reference]]