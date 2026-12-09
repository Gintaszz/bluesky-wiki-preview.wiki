# Entering Aircraft Callsigns

When a command asks for an aircraft callsign (shown as `acid` in the syntax), there are several ways to provide it.

### Callsign text
Type the callsign of the aircraft. The callsigns of existing aircraft are shown next to the aircraft symbols on the map.

### Clicking the aircraft
When you click an aircraft on the map, its callsign is copied to the command line.

### Callsign first
Most aircraft commands can also be typed with the callsign *before* the command. These two lines do the same:

    ALT KL001 FL100
    KL001 ALT FL100

### Groups
Wherever a callsign is expected, you can also use the name of a group defined with [[GROUP]]. The command is then applied to all aircraft in the group:

    GROUP ARRIVALS KL001 KL002
    ALT ARRIVALS FL100

Some commands (e.g. [[NORESO]], [[ZONER]]) accept several callsigns at once.

> **Note:** in older versions of BlueSky, `*` could be used for the most recently created aircraft. This no longer works: `*` now means "use the default value" for an optional argument (see [[Command Reference]]).

[[Back to command reference.|Command Reference]]
