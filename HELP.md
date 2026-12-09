# HELP: Help
Show help on a command: its syntax, its synonyms, and where it is implemented in the source code. Without arguments, HELP explains itself.

Synonyms: ?

**Usage:**

    HELP [command]
    HELP >filename

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
command|txt|No|Command name on which help is required
>filename|txt|No|Write the help text of all commands to a CSV file

**Example:**

    HELP ADDWPT

gives:

    ADDWPT acid, (wpname/lat,lon),[alt],[spd],[afterwp],[beforewp]
    Usage:
    ADDWPT acidx,args
    Command aliases: WPTYPE
    Function addwptStack(), implemented in bluesky/traffic/route.py on line 163

The first line is the syntax of the command. In the GUI, the last line is a link that opens the source file.

> **Notes:**
> * The `HELP PDF` option of older BlueSky versions no longer exists.
> * **Known issue (BlueSky 1.1.x):** `HELP >filename` currently fails with the error `'Command' object has no attribute 'parsers'`.

See also: [[DOC]] for the longer documentation of a command, and the [[Getting Help]] tutorial.

[[Back to command reference.|Command Reference]]
