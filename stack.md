# The stack module
BlueSky gives complete control over the simulation through its own 'scripting language' called [TrafScript](https://www.researchgate.net/profile/Jacco_Hoekstra2/publication/304490055_BlueSky_ATC_Simulator_Project_an_Open_Data_and_Open_Source_Approach/links/5771118408ae6219474a345d.pdf). The stack is the module that parses these commands. A complete list of built-in stack commands can be found [[here|Command Reference]].

Stack commands can come from four sources:
* From scenario files. These consist of a time-stamped list of TrafScript commands, which together can be run as a complete scenario.
* From network communication to/from BlueSky. BlueSky can be connected over TCP to send it simulation commands.
* Directly from the interface. The BlueSky interface has a command line, that can be used to interact with the simulation using TrafScript commands.
* From inside a plugin, using the `stack()` function defined below.

## Stack functions:

### get_scenname()
This function returns the name of the currently running scenario. This corresponds either to the name given by the [[SCEN]] command, or otherwise the filename of the scenario that was loaded.

### stack(cmdline)
Stack a TrafScript command given by `cmdline`. For example:

```python
from bluesky import stack
stack.stack('PAN KLAX;ZOOM 2')
```

Puts the command on the stack to pan the radarscreen to LA airport, and set the zoom to two. This will be executed the next time the stack is updated.
