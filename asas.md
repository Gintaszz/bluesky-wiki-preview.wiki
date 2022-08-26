<!--- Command-Reference/ASAS -->
# ASAS: Toggle Airborne Separation Assurance
The Airborne Separation Assurance System (ASAS) is used 

**Usage:**

    ASAS ON/OFF

**Conflict Detection:**

By default, Bluesky uses a state-based conflict detection (statebased.py). This can be called with the command:

    CDMETHOD STATEBASED

Other conflict detection modules may be added. These module should inherit from the ConflictDetection class (detection.py), and should overwrite function  detect().

**Conflict Resolution:**

By default, Bluesky uses MVP.

Additionally, conflict resolution methods can be added through plugins 

RESO OFF


