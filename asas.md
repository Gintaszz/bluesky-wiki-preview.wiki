<!--- Command-Reference/ASAS -->
# ASAS: Toggle Airborne Separation Assurance
The Airborne Separation Assurance System (ASAS) is used to perform conflict detection and resolution between agents.

**Usage:**

    ASAS ON/OFF

When ASAS is on, it is called every asas_dt seconds. This value can be set in settings.cfg:

    # ASAS update interval [sec]
    asas_dt = 1.0

Conflict detection and resolution are called

When ASASS is off, aircraft simply follow their trajectory

**Conflict Detection:**

By default, Bluesky uses a state-based conflict detection (statebased.py). The state-based method receives the current traffic information and performs the following calculations:

- Calculates the current distance and quadrant between all aircraft (note numpy is used for vectorial calculation)
- Calculates distance at CPA by finding the closest distance between all aircraft
- Horizontal conflicts are detected when distance at CPA < minimum separation (rpz)
- Checks for altitude differences between aircraft. In situations where aircraft are at a vertical distance > minimum vertical separation (hpz) these are removed from the vertical conflicts
- Detected conflicts are returned to the detection.py class

Other conflict detection modules may be added. This module should inherit from the ConflictDetection class (detection.py), and should overwrite function detect(). This new module can be called with the command:

    CDMETHOD MODULE-NAME


**Conflict Resolution:**

Conflict resolution can be turned on and off through the following command:
  
    RESO ON/OFF

By default, Bluesky uses MVP. However, other conflict resolution methods can be added through plugins (see as reference ssd.py). A conflict resolution plugin must inherit from ConflictResolution.py and overwrite the resolve() function. This new conflict resolution method should be set by:

    RESO NAME 

The plugin must also be activated in settings.cfg:

    enabled_plugins = ['NAME']

**ASAS overwritting AutoPilot**

When an aircraft is in conflict


** Preventing Bouncing Conflicts**


** Return to route after conflict**