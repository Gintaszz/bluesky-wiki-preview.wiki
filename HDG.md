# HDG: Heading command
Heading command (autopilot). This is a basic autopilot heading mode. So this command disengages the LNAV mode. If you want the aircraft to follow the route again, use the "acid LNAV ON" command.

Synonyms: HEADING, TURN

**Usage:**

    HDG acid,hdg (deg,True)

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|Aircraft id
hdg|float|Yes|Aircraft heading [deg] [1]
type|deg/True|No|Heading type 

[1] The heading of the aircraft can be given by clicking the screen with the mouse. The aircraft will fly from its start coordinates, heading towards the clicked location.

**Example:**

    HDG KL001 270

[[Back to command reference.|Command Reference]]