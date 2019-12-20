# BlueSky plugins
The easiest way to extend BlueSky is to create a self-contained plugin. In BlueSky, a plugin can:

- Add new commands to the [[command stack|stack]], in addition to the [[standard commands|Command Reference]].
- Define new per-aircraft states.
- Define functions that are periodically called by the simulation.
- Re-implement parts of BlueSky by [subclassing BlueSky classes](#subclassing-bluesky-core-implementations).

Inside a plugin you have direct access to the [[Traffic]], [[Simulation]], [[Screen]], and [[Navdb]] simulation objects. In a plugin, you can also import the [[stack]] module to interact with the simulation by stacking commands, import [[settings]] to get access to application-wide settings (and add your own, plugin-specific settings), and import [[tools]] to get access to BlueSky tools such as aerodynamic functions, geographic functions, datalogging, networking, and more. The example below is also available in the `plugins` folder in the BlueSky distribution, and [here](https://github.com/ProfHoekstra/bluesky/blob/master/plugins/example.py).

## Using existing plugins
To be able to use a plugin in BlueSky, put it in your `plugins` directory (in the bluesky root folder when you run BlueSky from source, or in `$home/bluesky/plugins` when you run a packaged version of BlueSky). On startup, BlueSky automatically detects the available plugins in this folder. You can enable a plugin from the BlueSky command line using the [[PLUGINS]] command. If you want to automatically load particular plugins on startup add the following to your bluesky settings file (settings.cfg, situated either in the bluesky root folder when you run from source, or in `$home/bluesky`):
```python
enabled_plugins = ['plugin1', 'plugin2', ..., 'pluginn']
```
Here, `'pluginn'` is the name you give your plugin. These names are not case-sensitive.

## Creating plugins
BlueSky plugins are basically plain python modules, which have at least an `init_plugin()` function that, in addition to your own plugin initialization, defines and returns two specific plugin configuration dicts. In addition, BlueSky can use the docstring of the module as a description text of the plugin in the BlueSky interface. Together with any other imports you may have, the first couple of lines of your plugin will look like this:

```python
""" BlueSky plugin template. The text you put here will be visible
    in BlueSky as the description of your plugin. """
# Import the global bluesky objects. Uncomment the ones you need
from bluesky import stack  #, settings, navdb, traf, sim, scr, tools
```

Here, the docstring should be used to describe your plugin. From BlueSky, you can import the [[navdb|Navdb]], [[traf|Traffic]], and [[sim|Simulation]] objects as inputs, [[stack]] and [[scr|Screen]] as outputs. You can import the [[settings]] module to get access to the global BlueSky settings, and to specify default values for configuration parameters of your plugin that you want stored in the central `settings.cfg` file. The [[tools]] module provides access to BlueSky functions and constants for aerodynamic calculations, geographic calculations, network access, and data logging.

### Initialization of your plugin
BlueSky recognises a python script as a plugin if it contains an `init_plugin()` funtion, which defines a configuration dict and a stack function dict, and returns those two when it is called.

```python
### Initialization function of your plugin. Do not change the name of this
### function, as it is the way BlueSky recognises this file as a plugin.
def init_plugin():

    # Addtional initilisation code
```

The configuration dict specified in the init function is used to define the basic properties of the module, and to connect its update function(s). In this dict, `plugin_name` and `plugin_type` specify the name and type of the module, respectively. The plugin name can be anything, but is not case sensitive. The plugin type for now is limited to 'sim', but may in the future also include 'gui'. By default, your plugin's update function(s) are called every timestep of the simulation. If your plugin needs less frequent updates use `update_interval` to provide an update interval.

```python
    # Configuration parameters
    config = {
        # The name of your plugin
        'plugin_name':     'EXAMPLE',

        # The type of this plugin.
        'plugin_type':     'sim',

        # Plugin update interval in seconds.
        'update_interval': 2.5,

        # Update at the end of a timestep.
        'update':          update,

        # Update at the beginning of a timestep.
        'preupdate':       preupdate
        }
```

Finally, there are two types of update function you can provide in the configuration dict. The `'update'` function is called _**after**_ traffic is updated. Use this if you want to do things as a result of what happens in traffic. If you need to do something _**before**_ traffic is updated please use `'preupdate'`. Updating before traffic can, for instance, be useful if your plugin generates commands that control. Updating after traffic can, for instance, be useful if you do something as a result of aircraft actions, such as logging data. Note, that neither update function is mandatory; you can provide only one, or even neither if all you want is to add stack functions to BlueSky.

The second dict is used to add your own functions to the [[stack]]. Stack functions are the core of BlueSky, and provide the means to create and control a simulation. For a list of the default BlueSky stack functions, look [[here|Command Reference]].

```python
    stackfunctions = {
        # The command name for your function
        'MYFUN': [
            # A short usage string. This will be printed if you type HELP <name> in the BlueSky console
            'MYFUN ON/OFF',

            # A list of the argument types your function accepts.
            '[onoff]',

            # The name of your function in this plugin
            myfun,

            # a longer help text of your function.
            'Print something to the bluesky console based on the flag passed to MYFUN.']
    }
```

In the stack function dict, the _key_ corresponds to the command name, and the _value_ is a list containing:

- A short usage string.
- A list of argument types that your function accepts (see [[stack]] documentation for more information).
- A reference to the function you want to connect to the stack.
- A longer help text of your function.

Functions linked to the BlueSky stack in this way are expected to return either nothing, just a boolean indicating success, or a boolean and an accompanying string that will be printed to the BlueSky console. The functioning of the stack is explained in more detail [[here|stack]].

The `init_plugin()` ends by returning the two dicts:
```python
    # init_plugin() should always return these two dicts.
    return config, stackfunctions
```

After the `init_plugin()` you can define the actual implementation of your plugin. In this case, we define an `update()`, and a `preupdate()` function, and one additional stack function `myfun()`.

```python
### Periodic update functions that are called by the simulation. You can replace
### this by anything, so long as you communicate this in init_plugin

def update():
    stack.stack('ECHO MY_PLUGIN update: creating a random aircraft')
    stack.stack('MCRE 1')

def preupdate():
    pass

### Other functions of your plugin
def myfun(flag=True):
    return True, 'My plugin received an o%s flag.' % ('n' if flag else 'ff')
```

## Inputs and outputs
Its likely that you are designing a plugin to interact in some way with objects in the simulation. By default, you can access data from the simulation as _**input**_ by directly accessing the corresponding objects. For example, if I want to access the position of all aircraft in the simulation, I would do the following:

```python
from bluesky import traf, scr
import numpy as np
# ...

def update():
    # I want to print the average position of all aircraft periodically to the
    # BlueSky console
    scr.echo('Average position of traffic lat/lon is: %.2f, %.2f'
        % (np.average(traf.lat), np.average(traf.lon)))
```

For all available inputs, have a look at [[Traffic]], [[Simulation]], and [[Navdb]].

Sending commands through the [[stack]] is the default way to _**output**_ to the simulation. For instance, if the result of a plugin is to add a waypoint to the route of a particular aircraft, you can do the following:

```python
from bluesky import stack
# ...

def update():
    # ... exiting stuff happens before here, where an aircraft ID is found, and a waypoint name
    ac  = 'MY_AC'
    wpt = 'SPY'
    stack.stack('ADDWPT %s %s' % (ac, wpt))
```

Of course it is perfectly possible to avoid going through the stack here, and instead directly modify the data in, e.g., the `traf` object. In fact, there will be more advanced situations where this is even required. Nevertheless, going through the stack is preferred, as the syntax of stack commands doesn't change, while the layout of the code and objects behind it may, making direct modifications from inside a plugin a brittle implementation.

## Subclassing BlueSky core implementations
In BlueSky, several core classes can be subclassed to add or replace functionality. Currently, these are 
[[Conflict Detection|asascd]], [[Conflict Resolution|asascr]], the [[Wind model|windsim]], the [[Turbulence model|turbulence]], the [[ADSB model|adsb]], the [[Route|route]] object, the [[Autopilot logic|ap]], and the [[ActiveWaypoint|activewp]] object.

Subclassing is performed in a regular manner. For example, subclassing the Route object in a plugin, your code could look like this:

    from bluesky.traffic import Route

    class MyRoute(Route):
        def __init__(self):
            super().__init__()
            # my initialisation here

        def delwpt(self,delwpname,iac=None):
            success = super().delwpt(delwpname, iac)
            # do something with your own data
            return success

When running BlueSky, and loading this plugin, the new route implementation becomes available, and can be selected with the `IMPLEMENTATION` command:

    IMPL ROUTE MYROUTE

The complete example can be found [here](https://github.com/ProfHoekstra/bluesky/blob/master/plugins/example.py), and in the `plugins` folder in your BlueSky installation.