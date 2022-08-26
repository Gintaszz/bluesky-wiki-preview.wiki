# Autopilot Logic
Bluesky contains a simulation of autopilot behavior, which makes aircraft fly in a realistic way. The autopilot contains five parameters that indicate in what direction the autopilot wants to fly, steering towards the next waypoint. The parameters from the autopilot are used by the [pilot](pilot) class, to steer the aircraft properly.

The Autopilot class is a subclass of the [dynamic array](dynamicarray), which means that properties are stored for each aircraft. Indeed, the autopilot contains the following parameters arrays:

Name|Data type|Description
----|-----|-----------
trk|float| Desired track \[deg\]
spd|float| Desired ground speed \[m/s\]
tas|float| Desired TAS \[m/s\]
alt|float| Desired altitude \[m\]
vs|float| Desired vertical speed \[m/s\]
----|-----|-----------
dist2vs|float| Distance to top of descent \[m\]
swvnavvs|bool| Switch whether to use a given vertical speed or not \[-\]
vnavvs|float| Vertical speed used by VNAV \[m/s\]
----|-----|-----------
orig|string|Four letter code of origin airport \[-\]
dest|string|Four letter code of destination airport \[-\]
----|-----|-----------
route|[Route](route) object| contains a number of [waypoints](waypoint) for navigation

## Autopilot Logic
The autopilot makes the aircraft fly toward the intended destination. 

**Route following**

The route of an aircraft can be defined through waypoints. THe command ADDWPT can be used as follow:

   ADDWPT acid,wpt/txt,[alt,spd,wpinroute,wpinroute]

Example of a complete route:

    CRE,AC0001,MAVIC,-0.07996323,0.09993262,329.69537250,100,30.00000000
    ORIG,AC0001,-0.07996323,0.09993262
    DEST,AC0001,0.00776849,0.04865687
    ADDWPT,AC0001,-0.05364372,0.08454988,100,29.96929608
    ADDWPT,AC0001,-0.02825476,0.06971103,100,29.96929608
    ADDWPT,AC0001,0.00776849,0.04865687,0.0,30.00000000
    LNAV,AC0001,ON
    VNAV,AC0001,ON

In the previous example, three waypoints were added to the fight path of the aircraft. The aircraft will start at the creation point (CRE), and will follow each waypoint in order. 

At any moment, each aircraft has an active waypoint. (If there are no waypoints, either because no waypoints were defined, or because the aircraft has passed the last waypoint, the aircraft will simply continue forward with its current state). At each time step, AutoPilot verifies whether the active waypoint has been reached.

When the next waypoint requires a change in direction, the aircraft will need to turn. This can be done by:

- Flyby:
- Flyturn:

**Lateral/Vertical following**

The user can activate or deactivate lateral navigation with the use of the [LNAV] command. Vertical navigation can be enabled or disabled with the [VNAV] command. If an aircraft was flying a route when navigation was turned off, it will maintain its current direction. If, at a later point in the simulation, navigation is turned on again, the aircraft will resume its route to the old waypoint.

If LNAV is turned off, VNAV is automatically turned off as well.

* When an aircraft is given a [HDG],[ALT] or [SPD] command, the aircraft will automatically turn navigation off and follow the new directions.

* If the current waypoint is above the aircraft (and VNAV is on), the aircraft will start climbing to the desired altitude. If the current waypoint is below the aircraft, the aircraft will descend as late as possible, limited by the given [VS] and groundspeed.

* If an aircraft does not have a route, but is given a [destination](DEST), it will consider this destination the only waypoint of a new route, and start flying in that direction. 

* At the end of the route, if no more waypoints exist, the aircraft will contain flying in the current direction.