# PERF: Performance model
Select the aircraft performance model. Without arguments, the current model and the available models are shown. The default is OpenAP (see [[OpenAP|openap]]).

|Model|Description
|---|---
|OPENAP|Open-source [OpenAP](https://github.com/TUDelft-CNS-ATM/openap) model (default)
|LEGACY|The original BlueSky performance model
|BADA|EUROCONTROL BADA 3; only available when the (licensed) BADA files are installed
|OFF|No performance limits

To *show* the performance data of an aircraft, use [[PERFSTATS]].

**Usage:**

    PERF [model]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
model|txt|No|OPENAP, LEGACY, BADA or OFF

**Example:**

    PERF LEGACY

> **Known issue (BlueSky 1.1.x):** switching the performance model while there are aircraft in the simulation causes an error (`'CoeffBS' object has no attribute 'atype'`) and leaves the simulation in a broken state. Select the model at the start of a scenario, before creating aircraft, or use [[RESET]] first.

[[Back to command reference.|Command Reference]]
