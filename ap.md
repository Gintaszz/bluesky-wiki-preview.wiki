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

* When the [route](route) object contains waypoints, the aircraft will fly the trajectory from waypoint to waypoint. The specific flight plan data for each leg of the journey is found within the [waypoint](waypoint) objects. If no route information is provided for an aircraft, it will continue flying in the current direction.

* The user can activate or deactivate lateral navigation with the use of the [LNAV] command. Vertical navigation can be enabled or disabled with the [VNAV] command. If an aircraft was flying a route when navigation was turned off, it will maintain its current direction. If, at a later point in the simulation, navigation is turned on again, the aircraft will resume its route to the old waypoint.

* If LNAV is turned off, VNAV is automatically turned off as well.

* When an aircraft is given a [HDG],[ALT] or [SPD] command, the aircraft will automatically turn navigation off and follow the new directions.

* If the current waypoint is above the aircraft (and VNAV is on), the aircraft will start climbing to the desired altitude. If the current waypoint is below the aircraft, the aircraft wil descend as late as possible, limited by the given [VS] and groundspeed.

* If an aircraft does not have a route, but is given a [destination](DEST), it will consider this destination the only waypoint of a new route, and start flying in that direction. 

* At the end of the route, if no more waypoints exist, the aircraft will contain flying in the current directions.