# CLRCRECMD: clears CRECMD list

Clears CRECMD list: the lists with traffic command which will be issued for each aircraft when it has been created. No arguments need, it will only report the number of commands which were in the deleted list.

Note: To check the list instead of clearing it, use "CRECMD ?".

**Usage:**

    CLRCRECMD

**Arguments:**
None


**Example:**

    CRECMD SPD 250
    CLRCRECMD

> **Known issue (BlueSky 1.1.x):** when the list is not empty, CLRCRECMD gives the error `Error calling function implementation of CLRCRECMD`. This is caused by a bug in the confirmation message.

[[Back to command reference.|Command Reference]]