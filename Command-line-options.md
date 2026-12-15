If you installed BlueSky with pip, start it with the `bluesky` command:

    bluesky [options] [scenariofile]

In a source installation, run `python BlueSky.py [options] [scenariofile]` in the BlueSky root folder instead. On Windows you can put this command in a `.bat` file, to start BlueSky with your favourite options by double-clicking it.

When started without options, BlueSky starts two processes:

- the BlueSky server together with the GUI,
- one simulation node.

With the options below you can load a scenario at startup, or start BlueSky in a different mode. For examples of running BlueSky without GUI, see the [[Batch and headless runs]] tutorial.

Argument                       |   Description
-------------------------------|---
`scenariofile` or `--scenfile <file>` |   Load this scenario file on startup, as with [[IC]].
`--configfile <file>` |   Load settings from a custom configuration file instead of `settings.cfg`.
`--workdir <folder>`  |   Use this BlueSky folder (with `scenario`, `output`, `settings.cfg`, ...) instead of the current folder or `bluesky` in your home folder.
`-h,--help`           |   Show the possible command-line arguments.
`--headless`          |   Start the simulation server and its simulation nodes, without GUI. A server started in headless mode makes itself visible through UDP discovery, so any BlueSky client that is started afterwards can find it. Used to run [[BATCH]] files on a computer without a screen.
`--client [address]`  |   Start the GUI only, and connect it to an already running server, for example `bluesky --client localhost`. Several clients can connect to the same server. Without an address, the client searches for servers using UDP discovery and shows a list to choose from.
`--console [address]` |   Start a text-based (terminal) client, to connect to an already running server.
`--sim`               |   Start only one simulation node, which connects to a running server.
`--detached`          |   Start only one simulation node, without networking and without GUI. The simplest way to run one scenario without GUI; put `FF` at the start and `QUIT` at the end of the scenario.
`--discoverable`      |   Make the simulation server discoverable. (Default in headless mode.)
`--groupid <id>`      |   Set (part of) the connection id yourself instead of generating a random one.
