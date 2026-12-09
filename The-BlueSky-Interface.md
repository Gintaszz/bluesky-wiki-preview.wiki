![Main](images/bluesky_main.png)

When you start BlueSky with its default Qt interface, it looks similar to the image above (here with 20 random aircraft created with `MCRE 20`). The interface consists of the following elements:

### Menu bar (orange)
**File** lets you open and save scenarios and open the settings window, **View** → *Reset view* resets the map view, **Connections** is used to connect to a BlueSky server on another computer, and **Help** opens the documentation.

### Main map view (yellow)
The top-down view of the traffic situation. Aircraft are shown with a label giving their callsign, altitude (or flight level) and speed. The map also shows airports (squares), waypoints (triangles), coastlines and borders, and any areas or lines you define. Aircraft in conflict are drawn in orange (see [[ASAS scenarios]]).

You can move the map by dragging it with the mouse, and zoom with the scroll wheel. Clicking an aircraft or waypoint puts its name on the command line.

The small ◀ arrow on the right edge of the map opens a side panel with lists of the aircraft, areas and scenario commands.

### Simulation state (green)
The status bar shows:

* **t**: the simulation time
* **Δt**: the simulation time step
* **Speed**: how many times faster than real time the simulation runs
* **UTC**: the simulated clock time
* **Mode**: Init (nothing loaded yet), Operate (running) or Hold (paused)
* **Aircraft**: the number of aircraft
* **Conflicts** and **LoS**: the current/total number of conflicts and losses of separation

These are explained in the [[Sim commands]] tutorial.

### Camera controls (magenta)
Six buttons to move the map view west, east, north or south, and to zoom in or out. The [[PAN]] and [[ZOOM]] commands do the same.

### Simulation controls (blue)
Buttons for frequently used commands, in three tabs on the left side:

* **Sim**: Op (start/continue), Hold (pause), FF (fast forward), FF10 (fast forward 10 seconds), IC (open a scenario file) and IC IC (open the previous scenario again).
* **Gui**: display toggles: AC (aircraft), PZ (protected zones), APT (airports), WPT (waypoints), LBL (aircraft labels) and MAP (satellite map).
* **Cust**: empty by default; space for custom buttons.

### Text output (cyan)
Shows the replies to your commands, for example the output of [[HELP]] or [[POS]], and messages from scenario files ([[ECHO]]). The ◀ arrow on its right edge opens a list of the running simulation nodes. You can drag the dotted handle above the text output to make it larger.

### Command line (red)
This is where you type commands, see the [[Command Reference]]. Press Enter to execute a command. The up and down arrow keys go through the previous commands.

Next tutorial: [[Getting Help]]
