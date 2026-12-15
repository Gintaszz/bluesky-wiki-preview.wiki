# Batch simulation
A batch file is a scenario file that contains several scenarios. Each scenario starts with [[SCEN]] and must end with `HOLD`; use `FF` to run it as fast as possible:

```
00:00:00.00>SCEN run1
00:00:00.00>PCALL myscenario.scn
00:00:00.00>FF
00:30:00.00>HOLD

00:00:00.00>SCEN run2
00:00:00.00>PCALL myscenario.scn
00:00:00.00>RESO MVP
00:00:00.00>FF
00:30:00.00>HOLD
```

Start it with the [[BATCH]] command, in the GUI or in a scenario that you load at startup:

    BATCH mybatch.scn

The scenarios are run in parallel, each in its own simulation process, with at most one process per CPU core. Log files get the name of the scenario given with `SCEN`. To run a batch without GUI, start BlueSky with `bluesky --headless --scenfile <scenario with the BATCH command>`.

For a complete example, see the [[Batch and headless runs]] tutorial.
