BlueSky has two built-in ways to get help on a command: HELP, which shows a short summary in the console, and DOC, which opens the documentation page of the command in a separate window.

# HELP
To get information about a specific command, type HELP followed by the command in the command line. For instance:

    HELP ADDWPT

gives the following output in the console:

![HELP ADDWPT output](images/bluesky_help_output.png)

* The first line shows how to type the command: `ADDWPT acid, (wpname/lat,lon),[alt],[spd],[afterwp],[beforewp]`. Arguments between square brackets are optional. See [[Command Reference]] for the meaning of the argument types, such as [[Aircraft ID]] and [[Altitude]].
* **Usage** shows the arguments as the command parser sees them.
* **Command aliases** lists other names for the same command (here: WPTYPE).
* The last line tells you which Python function implements the command, and where. Clicking it opens the source file. This is useful if you want to know exactly what a command does.

HELP without a command explains the HELP command itself.

> **Note:** older versions of BlueSky had a `HELP PDF` option that opened a PDF with all commands. This option no longer exists; use the [[Command Reference]] instead.

# DOC
For more detailed documentation, type DOC followed by the command:

    DOC ADDWPT

This opens a documentation window with the page of that command:

![DOC ADDWPT window](images/doc_addwpt.png)

DOC without a command opens the command reference. Use the **Back** button to go back after following a link, and **Close** to close the window. If you don't see the window, it may have opened behind the main BlueSky window.

The documentation window shows a copy of the pages of this wiki that is included with BlueSky, so it can be older than the online version. It needs the PyQt6-WebEngine package; if that is missing, the window shows a message instead (see [[Troubleshooting]]).

Next tutorial: [[Aircraft Settings]]
