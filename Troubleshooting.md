# Troubleshooting
Solutions to common problems when installing and running BlueSky. If your problem is not listed, look at the [issues on GitHub](https://github.com/TUDelft-CNS-ATM/bluesky/issues) or open a new one.

## The GUI does not start on Linux (Qt "xcb" error)
**Symptom:** after installing BlueSky, the GUI does not open and the terminal shows a message like:

    qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
    qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.

**Cause:** PyQt6 needs some X11 libraries that are not installed by default on all Linux distributions.

**Solution** (Ubuntu/Debian):

    sudo apt install libxcb-cursor0 libxcb-xinerama0 libxcb-randr0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1

## The DOC command shows an error instead of documentation
The documentation window needs the Qt WebEngine package. Install it in the same Python environment as BlueSky:

    pip install PyQt6-WebEngine

## "Could not load compiled geo functions"
BlueSky has a compiled (C++) version of its geographic functions. If it is not built, BlueSky uses the slower Python version and shows this message. You can ignore it, or build the extensions by reinstalling from the source folder:

    pip install -e .

## A scenario saved with SAVEIC gives "Could not parse NP.FLOAT64(...)"
See the known issue on the [[SAVEIC]] page: open the .scn file and replace `np.float64(x)` by `x`.

## RESO only offers MVP
This is expected: other resolution methods are plugins. Load them first, e.g. `PLUGINS LOAD SSD`. See [[RESO]].

## A plugin does not load
`PLUGINS LIST` shows the available plugins. If loading fails, the terminal shows the reason; usually a missing Python package (for example `requests` for OPENSKY, `rtree` and `shapely` for GEOFENCE). Install it with pip and try again.
