# PLUGINS: Manage plugins
List the available plugins, or load a plugin.

BlueSky looks for plugins in the `plugins` directory (in the bluesky root folder when you run BlueSky from source, or in `$home/bluesky/plugins` when you run a packaged version of BlueSky). On startup, BlueSky automatically detects the available plugins in this folder. If you want to automatically load particular plugins on startup add the following to your bluesky settings file (`settings.cfg`, situated either in the bluesky root folder when you run from source, or in `$home/bluesky`):
```python
enabled_plugins = ['plugin1', 'plugin2', ..., 'pluginn']
```
Here, `pluginn` is the name you give your plugin.

Synonyms: PLUG-IN, PLUG-INS, PLUGIN, SIMPLUGIN

**Usage:**

    PLUGINS [LIST]
    PLUGINS LOAD plugin
    PLUGINS plugin

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
LIST/LOAD| txt | No | LIST (default) shows the running and available plugins; LOAD loads a plugin (ENABLE works too)
plugin| txt | No | The name of the plugin to load. `PLUGINS name` without LOAD also loads it

**Example:**

    PLUGINS LIST
    PLUGINS LOAD SSD

> **Note:** plugins cannot be unloaded while BlueSky is running. The `PLUGINS REMOVE` option described in older documentation does not exist. To stop using a plugin, remove it from `enabled_plugins` and restart BlueSky.

[[Back to command reference.|Command Reference]]
