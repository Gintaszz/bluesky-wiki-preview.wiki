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

Next to that, the autopilot also contains a [Route](route) object for each aircraft, which in its turn consists of a number of [waypoint](waypoint) objects.

## Autopilot Logic

