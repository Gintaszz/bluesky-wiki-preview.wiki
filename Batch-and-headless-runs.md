# Batch and headless runs
For research you often want to run the same scenario many times, for example with different settings, and you don't need to watch it. In this tutorial you will run the scenario of the [[Areas and data logging]] tutorial:

1. once, without the GUI, as fast as possible;
2. three times with different conflict resolution settings, using a *batch file*, first from the GUI and then without it;
3. three times from your own Python script.

At the end you'll compare the log files of the three runs.

## Before you start
Do the [[Areas and data logging]] tutorial first: this tutorial uses its scenario. Then download these files.

Save these in your BlueSky `scenario` folder, next to `areas-logging.scn`:

* [run-logging.scn](scenarios/tutorial/run-logging.scn)
* [batch-logging.scn](scenarios/tutorial/batch-logging.scn)
* [start-batch.scn](scenarios/tutorial/start-batch.scn)

Save these in your BlueSky folder, the folder that contains `scenario` and `output`:

* [compare_runs.py](scenarios/tutorial/compare_runs.py)
* [run_batch.py](scenarios/tutorial/run_batch.py)

If you installed BlueSky with pip, the BlueSky folder is `bluesky` in your home folder. All commands below are typed in a terminal in that folder, in the Python environment where BlueSky is installed. See [[Command line options]] for all options of the `bluesky` command.

## Step 1: One scenario without GUI
Start BlueSky with the `--detached` option:

    bluesky --detached --scenfile run-logging.scn

`--detached` starts only the simulation: no GUI, no network, and no extra processes. You'll see some messages while BlueSky loads, and after about a minute:

    Simulation node b'...' quitting.
    BlueSky normal end.

The `output` folder now contains three new log files with `run-logging` in their names.

Without a GUI there is nobody to press buttons, so the scenario itself must say what to do. Have a look at `run-logging.scn`:

    00:00:00.00>PCALL areas-logging.scn
    00:00:00.00>FF
    00:00:00.00>SCHEDULE 00:30:00 QUIT

* [[PCALL]] loads all commands of `areas-logging.scn` into this scenario.
* [[FF]] without a time runs the simulation as fast as possible, until it is held. Without FF, BlueSky runs in real time and this run would take 30 minutes.
* `QUIT` stops BlueSky. Without it, BlueSky would wait forever once the scenario holds the simulation.

Why `SCHEDULE 00:30:00 QUIT` instead of simply `00:30:00.00>QUIT`? `areas-logging.scn` holds the simulation at 00:30:00 with `HOLD`. If both commands are at the same time, the `QUIT` from this file ends up *before* the `HOLD` from the PCALLed file, and the `HOLD` cancels the `QUIT`. BlueSky then never stops. [[SCHEDULE]] adds the `QUIT` after the commands that are already there for that time, so the order is right.

## Step 2: A batch file
A *batch file* is a scenario file that contains several scenarios. Have a look at `batch-logging.scn`:

    00:00:00.00>SCEN noreso
    00:00:00.00>PCALL areas-logging.scn
    00:00:00.00>FF

    00:00:00.00>SCEN mvp
    00:00:00.00>PCALL areas-logging.scn
    00:00:00.00>RESO MVP
    00:00:00.00>FF

    00:00:00.00>SCEN mvp-zone7
    00:00:00.00>PCALL areas-logging.scn
    00:00:00.00>RESO MVP
    00:00:00.00>ZONER 7
    00:00:00.00>FF

The rules are:

* Every scenario starts with [[SCEN]] and a name. Everything up to the next `SCEN` belongs to that scenario. The name is also used in the names of the log files.
* Every scenario must end with `HOLD`. Here the `HOLD` at 00:30:00 comes from `areas-logging.scn`. A held simulation is ready for the next scenario; without `HOLD` the batch never continues.
* Use `FF` to run as fast as possible.

The three scenarios are the same traffic with different settings: no conflict resolution, resolution with MVP, and MVP with a protected zone of 7 instead of 5 NM ([[ZONER]]).

The order of the commands matters. `ZONER 7` comes after the PCALL, so after the `ASAS ON` of `areas-logging.scn`. Switching on conflict detection resets the protected zone to the default 5 NM, so a `ZONER` *before* it would have no effect.

Start BlueSky normally, with the GUI, and type:

    BATCH batch-logging.scn

![The GUI during a batch run](images/batch_gui.png)

The GUI shows the first scenario, `noreso`. The other two scenarios run at the same time, each in its own simulation process in the background; you don't see them. BlueSky starts at most one simulation process for each CPU core of your computer. If there are more scenarios than processes, a process that finishes a scenario (at its `HOLD`) gets the next one.

After about a minute all three are done, and the GUI shows the `noreso` scenario on hold at 00:30:00. **Close BlueSky** now: only then are all log files completely written (see the [[Areas and data logging]] tutorial).

## Step 3: A batch without GUI
On a computer without a screen, for example a server that you use through `ssh`, start BlueSky with `--headless`. With `--scenfile` you give it a scenario that starts the batch. `start-batch.scn` contains only one line:

    00:00:00.00>BATCH batch-logging.scn

Start it:

    bluesky --headless --scenfile start-batch.scn

`--headless` starts the BlueSky server with its simulation processes, but no GUI. Unlike `--detached`, it can run several simulations at the same time.

The headless server doesn't print anything while the scenarios run, and it doesn't stop by itself. Each run takes about a minute, and the three run in parallel. After two minutes, press **Ctrl+C**. BlueSky stops all simulation processes, which completes the log files, and ends with:

    Server quit. Stopping nodes:
    Closing connections: done
    BlueSky normal end.

To see what a headless server is doing, connect a GUI to it: run `bluesky --client localhost` in a second terminal on the same computer. It shows one of the running simulations. Without `localhost`, BlueSky searches the network and shows a list of servers to choose from.

## Step 4: Compare the runs
Every run left three log files in `output`, with the name of its scenario in the file name, for example `CONFLOG_mvp_20261215_23-47-07.log`. Run:

    python compare_runs.py

The script reads the newest log files of each run and prints a table:

          run  conflicts  closest_nm  distance_nm  work_MJ
       noreso          3         0.5        415.4  44557.4
          mvp          3         7.1        415.2  44490.2
    mvp-zone7          3         9.3        415.0  44495.6

* **conflicts**: the last value in the CONFLOG file. In every run, three conflicts are detected.
* **closest_nm**: the smallest horizontal distance between two aircraft at the same level (less than 1000 ft apart), calculated from TRAFLOG. Without resolution KL101 and KL102 pass at 0.5 NM, a loss of separation. MVP keeps them more than 5 NM apart, and with `ZONER 7` more than 7 NM.
* **distance_nm** and **work_MJ**: the totals from FLSTLOG of all aircraft, inside the experiment area. They hardly change, so the resolution manoeuvres are small.

BlueSky has no random elements in this scenario. So you get exactly the same numbers in step 2 and step 3, and so will everyone else who runs these files.

## Step 5: Runs from Python
For larger studies it's often easier to control BlueSky from Python, for example to loop over many settings. Run:

    python run_batch.py

    noreso: finished at t = 1800 s
    mvp: finished at t = 1800 s
    mvp-zone7: finished at t = 1800 s

The script runs the three runs one after the other, in the same process, so it takes a few minutes. Then run `python compare_runs.py` again: you get the same table as in step 4.

The important part of `run_batch.py` is:

```python
import bluesky as bs

bs.init(mode='sim', detached=True)

runs = {
    'noreso':    [],
    'mvp':       ['RESO MVP'],
    'mvp-zone7': ['RESO MVP', 'ZONER 7'],
}

for name, commands in runs.items():
    bs.stack.stack('IC areas-logging.scn')
    bs.stack.stack(f'SCEN {name}')
    bs.sim.step()                        # loads the scenario
    bs.sim.step()                        # runs the scenario's commands at 00:00:00

    for cmd in commands:
        bs.stack.stack(cmd)

    while bs.sim.state != bs.HOLD:
        bs.sim.step()

bs.sim.reset()                           # closes the log files of the last run
```

* `bs.init(mode='sim', detached=True)` starts BlueSky inside your script, like `--detached`. See [[Importing BlueSky as a python package|importbs]].
* `bs.stack.stack()` gives BlueSky a command, just like typing it in the command line.
* `bs.sim.step()` runs one time step. It does not wait for real time, so a loop of steps runs as fast as possible, and you don't need `FF`.
* The scenario's own commands at 00:00:00 only run in the *second* step. That is why the script first steps twice and then gives its own commands. If you give them earlier, the `ASAS ON` of the scenario resets `ZONER 7`, and the `mvp-zone7` run gives the same results as `mvp`.

## Try it yourself
* Add a fourth scenario to `batch-logging.scn` with a lookahead time of 600 seconds (`DTLOOK 600`), and add it to `RUNS` in `compare_runs.py`.
* In `run_batch.py`, loop over protected zones of 3 to 10 NM and plot the closest approach against the zone radius.

See also: [[BATCH]], [[SCEN]], [[PCALL]], [[SCHEDULE]], [[Command line options]].
