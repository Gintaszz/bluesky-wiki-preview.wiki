# Creating BlueSky plugins
The easiest way to extend BlueSky is to create a self-contained plugin. In BlueSky, a plugin can add new commands to the [[command stack|Command Reference]], and has direct access to the [[Traffic]], [[Simulation]], [[Screen]], and [[Navdb]] simulation objects. In a plugin, you can also import the [[stack]] module to interact with the simulation by stacking commands, import [[settings]] to get access to application-wide settings (and add your own, plugin-specific settings), and import [[tools]] to get access to BlueSky tools such as aerodynamic functions, geographic functions, datalogging, networking, and more. The example below is also available in the `plugins` folder in the BlueSky distribution.

## Using existing plugins
To be able to use a plugin in BlueSky, put it in your `plugins` directory (in the bluesky root folder when you run BlueSky from source, or in `$home/bluesky/plugins` when you run a packaged version of BlueSky). On startup, BlueSky automatically detects the available plugins in this folder. You can enable a plugin from the BlueSky command line using the [[PLUGINS]] command. If you want to automatically load particular plugins on startup add the following to your bluesky settings file (settings.cfg, situated either in the bluesky root folder when you run from source, or in $home/bluesky):
```python
enabled_plugins = ['plugin1', 'plugin2', ..., 'pluginn']
```
Here, `pluginn` is the name you give your plugin.

**BlueSky plugin example**

```python
""" BlueSky plugin template. The text you put here will be visible
    in BlueSky as the description of your plugin. """
# Import the global bluesky objects. Uncomment the ones you need
from bluesky import stack  #, settings, navdb, traf, sim, scr, tools

### Initialization function of your plugin. Do not change the name of this
### function, as it is the way BlueSky recognises this file as a plugin.
def init_plugin():

    # Addtional initilisation code

    # Configuration parameters
    config = {
        # The name of your plugin
        'plugin_name':     'EXAMPLE',

        # The type of this plugin. For now, only simulation plugins are possible.
        'plugin_type':     'sim',

        # Update interval in seconds. By default, your plugin's update function(s)
        # are called every timestep of the simulation. If your plugin needs less
        # frequent updates provide an update interval.
        'update_interval': 2.5,

        # The update function is called after traffic is updated. Use this if you
        # want to do things as a result of what happens in traffic. If you need to
        # something before traffic is updated please use preupdate.
        'update':          update,

        # The preupdate function is called before traffic is updated. Use this
        # function to provide settings that need to be used by traffic in the current
        # timestep. Examples are ASAS, which can give autopilot commands to resolve
        # a conflict.
        'preupdate':       preupdate
        }

    stackfunctions = {
        # The command name for your function
        'MYFUN': [
            # A short usage string. This will be printed if you type HELP <name> in the BlueSky console
            'MYFUN ON/OFF',

            # A list of the argument types your function accepts. For a description of this, see ...
            '[onoff]',

            # The name of your function in this plugin
            myfun,

            # a longer help text of your function.
            'Print something to the bluesky console based on the flag passed to MYFUN.']
    }

    # init_plugin() should always return these two dicts.
    return config, stackfunctions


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