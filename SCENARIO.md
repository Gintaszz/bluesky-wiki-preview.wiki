# SCENARIO: Set the scenario name
Set the name of the current scenario. By default the name is the filename of the scenario loaded with [[IC]]; SCENARIO overrides it. The name is shown in the GUI and is used in the names of log files. SCENARIO is mostly used in [[batch]] files, where each SCENARIO line starts a new run (see the [[Batch and headless runs]] tutorial).

Synonyms: SCEN

**Usage:**

    SCENARIO name

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
name|string|Yes|Name of the scenario

**Example:**

    00:00:00.00>SCEN MyTest

[[Back to command reference.|Command Reference]]
