# IC: Initial Condition
Load a new scenario file (an initial condition), or re-load the previous scenario file again. When called without arguments an Open file dialog is shown. When called as:

    IC IC

the same scenario file is run as the last time an IC command was issued (which is saved in the file `ic.scn` in the scenario folder).

Loading a scenario always resets the simulation first, so all settings return to their defaults.

Synonyms: LOAD, OPEN

**Usage:**

    IC [IC/filename]

**Arguments:**

|Name|Type|Required|Description|
|---|---|---|---|
|IC|string|no|'IC IC' reloads the current initial condition.
|filename|string|no|Load the scenario in file 'filename'

**Example:**

    IC KL204.scn
    IC IC

> **Known issue (BlueSky 1.1.x):** on Linux (and other systems with case-sensitive file names) `IC IC` does nothing, because BlueSky looks for `IC.scn` while the file is called `ic.scn`. Type `IC ic` instead, or simply load the scenario again by its file name.

[[Back to command reference.|Command Reference]]