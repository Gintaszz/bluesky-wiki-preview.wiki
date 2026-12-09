# CD: Change scenario folder
Change the folder in which BlueSky looks for scenario files (used by [[IC]], [[PCALL]] and [[BATCH]]). Paths are relative to the current scenario folder.

Synonyms: CHDIR

**Usage:**

    CD path

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
path|txt|Yes|New scenario folder

**Example:**

    CD ASAS
    IC ASAS-SUPER4.scn

> **Known issue:** `CD` without an argument gives an error instead of showing the current folder.

[[Back to command reference.|Command Reference]]
