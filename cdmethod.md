# CDMETHOD: Conflict detection method
Select the conflict detection (CD) method. Without arguments, the current method and the available methods are shown. The built-in method is **STATEBASED**: it extrapolates the current position and velocity of all aircraft over the lookahead time (see [[DTLOOK]]) and reports a conflict when two aircraft would come closer than the protected zone (see [[ZONER]] and [[ZONEDH]]).

`ASAS` is a synonym: `ASAS ON` selects STATEBASED, `ASAS OFF` switches conflict detection off.

**Usage:**

    CDMETHOD [method]
    ASAS ON/OFF

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
method|txt|No|OFF, STATEBASED, or a method provided by a plugin

**Example:**

    CDMETHOD STATEBASED

See also: [[RESO]], the [[ASAS]] page and the [[ASAS scenarios]] tutorial.

[[Back to command reference.|Command Reference]]
