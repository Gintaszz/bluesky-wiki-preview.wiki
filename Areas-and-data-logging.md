# Areas and data logging
In this tutorial you will draw areas on the map, use them to remove aircraft that leave your region of interest, and record what happens during a simulation in log files. At the end you'll read the log files in Python and make a plot.

You'll learn to use:

* **Shapes**: [[BOX]], [[CIRCLE]] and [[POLY]] draw named areas on the map.
* **Areas**: [[AREA]] sets the *deletion area*, and [[EXP]] sets the *experiment area*.
* **Loggers**: [[CRELOG]] creates your own logger. [[CONFLOG]] and [[FLSTLOG]] are loggers that BlueSky already has built in.

## Before you start
Download these files:

* [areas-logging.scn](scenarios/tutorial/areas-logging.scn): save it in your BlueSky `scenario` folder.
* [plot_logs.py](scenarios/tutorial/plot_logs.py): save it in your BlueSky folder, the folder that contains `scenario` and `output`.

If you installed BlueSky with pip, the BlueSky folder is `bluesky` in your home folder. The last step also needs the Python packages `pandas` and `matplotlib`.

## Step 1: Draw shapes
Shapes are named areas that are drawn on the map. Type these two commands in the BlueSky command line:

    BOX NL 51.0 3.0 53.6 6.6
    CIRCLE CTR 52.31 4.76 30

`BOX` takes the latitude and longitude of two opposite corners. `CIRCLE` takes a centre point and a radius in nautical miles. You now have a box named NL around the Netherlands and a 30 NM circle named CTR around Schiphol.

Other shapes work the same way. For example, a triangle:

    POLY TRIANGLE 52.0 4.0 52.5 4.5 52.0 5.0

To remove a shape, delete it by name:

    DEL TRIANGLE

On their own, shapes are only drawings. They start to do something once you use them as an area.

## Step 2: Deletion area and experiment area
BlueSky knows two kinds of area. Both are provided by the `area` plugin, which is loaded by default.

* **Deletion area (`AREA`)**: an aircraft that *leaves* this area is deleted from the simulation. This keeps a long simulation from filling up with aircraft that have left the region you are studying. An aircraft that is created outside the area is not deleted; it is only deleted when it has been inside and then leaves.
* **Experiment area (`EXP`)**: the region you are measuring in. The conflict and flight statistics loggers only count what happens inside it. If you don't set an experiment area, the deletion area is used for this.

Both commands take the name of an existing shape:

    AREA NL
    EXP CTR

Type `AREA` or `EXP` without arguments to see the current setting, and `AREA OFF` to stop deleting aircraft.

## Step 3: Make your own logger
A logger writes the values of chosen variables to a file. A *periodic* logger does this every `dt` seconds, with one line per aircraft. Create one, choose its variables, and switch it on:

    CRELOG TRAFLOG 10.0 Aircraft states, logged every 10 s
    TRAFLOG ADD traf.id, traf.lat, traf.lon, traf.alt, traf.cas
    TRAFLOG ON

`CRELOG` creates a logger named TRAFLOG with an interval of 10 seconds. The rest of the line is a header text that is written at the top of the file. The logger then becomes a command of its own: type `TRAFLOG` to see its settings, `TRAFLOG ADD` to choose variables, and `TRAFLOG ON` / `TRAFLOG OFF` to start and stop it. `TRAFLOG ON 30` starts it with a different interval.

Which variables can you log? Use [[LSVAR]] to look around. `LSVAR` alone lists the top-level objects (`sim`, `traf` and the loaded plugins), and `LSVAR traf` lists everything that is stored for each aircraft:

    Attributes: ntraf, cond, wind, ..., id, type, lat, lon, distflown, alt, hdg, trk, tas, gs, ..., cas, M, vs, ...

Note that BlueSky works in SI units internally: `alt` is in metres and `cas`, `tas` and `gs` are in metres per second. See [[Data Logging]] for more about loggers.

## Step 4: Run the scenario
The scenario file contains the commands from steps 1 to 3, plus seven aircraft that cross the CTR circle. Two of them (KL101 and KL102) fly head-on at the same flight level, and KL107 descends from FL200 to FL60 through the levels of the others. [[ASAS]] is switched on so that BlueSky detects conflicts, but there is no resolution.

Load it:

    IC areas-logging.scn

![Areas and aircraft of the logging scenario](images/logging_areas.png)

The box and circle are drawn on the map, and within two minutes the status bar shows **Conflicts: 3/3**. (In this screenshot the waypoints and airports are hidden with `SHOWWPT 0` and `SHOWAPT 0`.)

If you already typed the commands of step 3 yourself, or if you load the scenario a second time, the console shows `Syntax error: Logger TRAFLOG already exists`. You can ignore this: the logger already exists, so `CRELOG` is not needed, and the next lines of the scenario still select the variables and switch it on. Speed up the simulation with [[FF]] (or the FF button) and let it run. The scenario stops by itself (`HOLD`) after 30 minutes of simulated time. By then all aircraft have left the NL box, and the aircraft counter in the status bar is back at 0.

## Step 5: Find the log files
First type:

    RESET

BlueSky keeps log lines in memory and only finishes writing the files when the loggers are closed. That happens when you reset the simulation, load another scenario, or close BlueSky. Until then the files can be incomplete or even empty.

The log files are in the `output` folder of your BlueSky folder. Each one is named `LOGGERNAME_scenarioname_date_time.log`:

    CONFLOG_areas-logging_20261215_23-21-04.log
    FLSTLOG_areas-logging_20261215_23-21-04.log
    TRAFLOG_areas-logging_20261215_23-21-04.log

You get three files, not one: setting an area automatically starts the two built-in loggers, CONFLOG and FLSTLOG. A new set of files is made every time you load the scenario. The commands you typed in steps 2 and 3, before loading the scenario, also made some files; they have no scenario name (for example `CONFLOG__20261215_23-22-45.log`) and you can delete them. All files are plain text: lines that start with `#` are the header, and the data are comma-separated.

**TRAFLOG**, your own logger, has one line per aircraft every 10 seconds. The second header line names the columns:

    # Aircraft states, logged every 10 s
    # simt, id, lat, lon, alt, cas
    0.00000000,KL101,52.71000000,4.10000000,3048.00000000,128.61100000
    0.00000000,KL102,51.91000000,5.42000000,3048.00000000,128.61100000

**CONFLOG** writes a line each time new conflicts are detected in which at least one aircraft is inside the experiment area. The second number is the total number of conflicts so far:

    78.00000000,1
    88.00000000,2
    95.00000000,3

**FLSTLOG** writes one line for each aircraft when it *leaves the experiment area*:

    799.00000000,KL101,0.00000000,748.00000000,59.98784347,59.98784347,3932.31916179,51.95534328,5.33500247,10000.00000000,288.71179553,0.00000000,135.00000000,False,10000.00000000,288.71179553,1500.00000000,135.00000000

Each line has 18 columns:

|#|Column|Unit|
|---|---|---|
|1|Time of leaving the experiment area|s|
|2|Call sign|-|
|3|Creation time|s|
|4|Time spent in the experiment area|s|
|5|Distance flown in the area, horizontal|NM|
|6|Distance flown in the area, 3D|NM|
|7|Work done in the area|MJ|
|8–9|Latitude, longitude|deg|
|10|Altitude|ft|
|11|True airspeed|kts|
|12|Vertical speed|fpm|
|13|Heading|deg|
|14|Conflict resolution active|True/False|
|15|Autopilot target altitude|ft|
|16|Autopilot target speed (TAS)|kts|
|17|Autopilot target vertical speed|fpm|
|18|Autopilot target heading|deg|

**Note:** The header of the FLSTLOG file lists 22 columns, but only the 18 columns in this table are written. The origin and destination columns are missing, and the header gives the last two columns in the wrong order. Use the table above.

Check the results: every aircraft flew straight through a 30 NM circle, so the distance flown in the area (column 5) is close to 60 NM for each of them.

## Step 6: Read the logs in Python
Open a terminal in your BlueSky folder and run the script you downloaded:

    python plot_logs.py

It prints a summary of the FLSTLOG file and plots the ground tracks and altitudes from TRAFLOG:

     t_exit    id  time_in_area   dist_nm      work_MJ
      795.0 KL107         672.0 60.000662  4330.640662
      799.0 KL101         748.0 59.987843  3932.319162
      ...

![Ground tracks and altitudes from the TRAFLOG file](images/logging_plot.png)

The important part of the script is how the files are read. The header lines start with `#`, so pandas skips them with `comment='#'`, and you give the column names yourself:

```python
import pandas as pd
traf = pd.read_csv('output/TRAFLOG_areas-logging_20261215_23-21-04.log',
                   comment='#', names=['simt', 'id', 'lat', 'lon', 'alt', 'cas'])
traf['alt_ft'] = traf['alt'] / 0.3048   # metres to feet
```

The script always reads the newest files. If the FLSTLOG file is empty, the script tells you so: either you didn't type `RESET` (or close BlueSky) first, or you stopped the simulation before any aircraft left the CTR circle.

## Try it yourself
* Switch on conflict resolution (`RESO MVP` after loading the scenario). How many conflicts does CONFLOG count now, and how does the distance flown change in FLSTLOG?
* Add `traf.gs` and `traf.vs` to TRAFLOG and plot the vertical speed of KL107.
* Replace the CTR circle by a polygon around your own region of interest.

**Next:** [[Batch and headless runs]] shows how to run this scenario many times automatically, without the GUI.
