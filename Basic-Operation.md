# Basic Operation
Bluesky, being open-source software, is completely customizable and suitable for ATM-research. Many different functionalities have been developed by scientific contributors. Several of the existing key-features are introduced below.

## Interface
Two user interfaces are available - one built with the Pygame library and the other built on Qt + OpenGL. The key difference is whether the visual output is computed by the CPU (Pygame) or on the graphics card (Qtgl). When [[running Bluesky for the first time|Running Bluesky]], the user is asked which interface to use - this choice is stored in the configuration text file _settings.cfg_. A specific choice for Pygame or Qtgl can also be made by running _bluesky_pygame.py_ or _bluesky_qtgl.py_

The same functional elements are present in both interfaces. The most important element is the command window (discussed in the paragraph below). Buttons for time control can be found, as well as switches for display of airports, navaids, aircraft labels etc.

## Command Window
The command window is the main interface between the user and the internal functions of Bluesky. This is where the user can enter [[commands | Command Reference]] to set up simulations, or to change them in runtime. Commands are entered as text, with arguments separated by spaces. The [[HELP]] command can be used to find more information about the specific commands.

## Scenario Files
Scenario files contain lines of commands for the command window. Additionally, each command is accompanied by a specific time stamp at which to execute it. Scenario files will therefore yield the exact same results when executed multiple times. Scenario files can be opened by Bluesky with the [[IC]] command.
The syntax of scenario files is explained in detail on [[this page|Scenarios]].

## Time Management
Simulations in Bluesky are standard performed in real-time, meaning that the elapsed time on screen is equal to the elapsed time in the simulation. Fast-time modus is also available, where a constant timestep is applied and the simulations are performed as fast as possible.

It is possible to have multiple simulations running in parallel in Bluesky. To do this, different simulation nodes can be created and each node is assigned processor power. During simulation, the results of a single node are displayed on the screen. It is possible to switch this display between nodes.

## Aircraft movement
Aircraft are the core of the ATM simulator. Different steering strategies are therefore available, to simulate different flight styles.

### Waypoints
Aircraft can be simulated to move through waypoints in the 

### Conflict resolution

### Ground traffic

## Performance

### Bluesky performance model

### BADA model

## Wind & weather

## Experiments

### Human-in-the-loop studies

### Data Logging

### Experiment Regions

[[Back to the homepage|Home]]