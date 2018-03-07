# ATALT: acid AT alt give a command
When an aircraft reaches a given altitude, execute the given command. reaching the altitude is detected by a sign change of the difference between current value and target value of the condition

The issued command can be any command for any a/c id. It coudl even be another ATALT command which will onyl be active after eraching this altitude.

**Usage:**

    acid ATALT alt, cmdtxt

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|Aircraft id
alt|float|Yes|[[Altitude]]
cmdtxt|string|Yes|Full command line to be issued when condition is met 

[[Back to command reference.|Command Reference]]