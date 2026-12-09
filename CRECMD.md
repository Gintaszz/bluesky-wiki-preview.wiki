# CRECMD: Commands for each new aircraft

Add a command to the create-command list. Every command in this list is issued for each aircraft right after it is created, with the ID of the new aircraft put in front. For example, after

    CRECMD COLOUR 255,0,0
    CRECMD VNAV OFF

creating an aircraft called KL204 automatically issues:

    KL204 COLOUR 255,0,0
    KL204 VNAV OFF

`CRECMD ?` shows the current list, and [[CLRCRECMD]] clears it.

**Usage:**

    CRECMD cmdtxt

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
cmdtxt|string|Yes|Full command line with traffic command to be issued upon creation, a/c id of new aircraft will be added before this line

**Example:**

    CRECMD SPD 250
    CRECMD ?
    CRE KL003 A320 52 4 0 FL100 200

[[Back to command reference.|Command Reference]]