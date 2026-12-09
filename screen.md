# The Screen object
`bs.scr` is the simulation's connection to the screen. In the normal (networked) version of BlueSky, the simulation runs in a separate process from the GUI. `bs.scr` is then a `ScreenIO` object ([screenio.py](https://github.com/TUDelft-CNS-ATM/bluesky/blob/master/bluesky/simulation/screenio.py)). It does not draw anything itself; it sends data to the connected GUI clients over the network.

ScreenIO periodically sends:

* **Simulation info** (once per second): simulation time, time step, speed, UTC, number of aircraft and conflicts. This is shown in the status bar of the GUI.
* **Aircraft data** (5 times per second): positions, altitudes, speeds and conflict state of all aircraft.
* **Route data**: the route of the selected aircraft.
* **Trails**: when [[TRAIL]] is on.

It also forwards requests from the simulation to the GUI, for example to open the file dialog (`IC` without a filename) or the documentation window ([[DOC]]).

## Using bs.scr in a plugin
Usually you don't need `bs.scr` directly. To show text in the console, use `stack.echo`, or return a message from your stack command:

```python
from bluesky import stack

@stack.command
def hello(name: 'txt'):
    ''' HELLO: Say hello. '''
    return True, f'Hello {name}!'
```

A few useful methods of `bs.scr`:

|Method|Description
|---|---
|`bs.scr.echo(text)`|Show text in the console of the GUI
|`bs.scr.showroute(acid)`|Show the route of an aircraft
|`bs.scr.colour(name, r, g, b)`|Set the colour of an aircraft, group or shape (used by [[COLOUR]])
|`bs.scr.addnavwpt(name, lat, lon)`|Show a custom waypoint (used by [[DEFWPT]])

When BlueSky is started with the pygame GUI, `bs.scr` is the pygame `Screen` object instead, which draws directly.
