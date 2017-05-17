# The Traffic object
In BlueSky, the traffic object contains all of the data that is actually simulated. This data can be aircraft-related (e.g., aircraft positions, velocities, etc.), but also other simulated aspects such as weather (a wind model, turbulence). In BlueSky, simulation entities such as aircraft are represented by multiple numpy vectors of properties, rather than individual objects, each owning the properties of a single entity. To find out why, look [[here|vecvsobj]]. The traffic object is accessible as a top-level import:
```python
from bluesky import traf
# Do stuff with traf
print traf.lat
...
```

## Traffic members
The following data are available in the traffic object:

**Basic aircraft information**

|Name|Unit|Description
|----|------|-----------------
id   |string| Aircraft callsign
type |string| Aircaft type

**Aircraft location and orientation**

|Name|Unit|Description
|----|----|-----------------
lat|deg| Aircraft latitude
lon|deg| Aircraft longitude
alt|m  | Aircraft altitude
hdg|deg| Aircraft heading
trk|deg| Aircraft track angle

**Aircraft velocities**

|Name|Unit|Description
|----|----|-----------------
tas    |m/s| Aircraft true airspeed
gs     |m/s| Aircraft ground speed
gsnorth|m/s| Aircraft ground speed
gseast |m/s| Aircraft ground speed
cas    |m/s| Aircraft calibrated airspeed
M      |-| Aircraft mach number
vs     |m/s| Aircraft vertical speed

**Atmospheric properties per aircraft**

|Name|Unit|Description
|----|----|-----------------
p    |N/m2|Air pressure
rho  |kg/m3|Air density
Temp |K|Air temperature
dtemp|K|Delta-t for non-ISA conditions

**Aircraft autopilot settings**

|Name|Unit|Description
|----|----|-----------------
aspd |m/s|Aircraft selected speed (CAS)
ama  |-|Aircraft selected speed above crossover altitude (Mach)
apalt|m|Aircraft selected altitude
avs  |m/s|Aircraft selected vertical speed
