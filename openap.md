The OpenAP performance model allows for using different types of aircraft and obtaining the performance results. For each aircraft type, parameters such as dimensions, limits, nominal cruise condition, and engine options are given.

OpenAP is one of the performance models available in Bluesky.

For more information refer to [OpenAP: The open-source aircraft performance model and associated toolkit](https://www.researchgate.net/publication/332013573_OpenAP_The_open-source_aircraft_performance_model_and_associated_toolkit)

# Enable OpenAP

In settings.cfg select the following option:
```python
# Select the performance model. options: 'openap', 'bada', 'legacy'
performance_model = 'openap'
```

# Databases

+ Aircraft
+ Engines
+ Drag polar
+ Kinematic (based on the results of a data-driven statistical model ([Wrap](https://github.com/junzis/wrap))
+ Navigation

# Available Aircraft Types

Types of fix wing aircraft are defined in:
[Aicraft Types](https://github.com/TUDelft-CNS-ATM/bluesky/blob/master/data/performance/OpenAP/fixwing/aircraft.json)

For rotors aircraft, the types are defined in:
[Rotor Types](https://github.com/TUDelft-CNS-ATM/bluesky/blob/master/data/performance/OpenAP/rotor/aircraft.json)

The name of each aircraft object identifies the name which should be used to create each aircraft type.


# Libraries
+ **thrust**: model to compute aircraft thrust
+ **drag**: model to compute aircraft drag
+ **fuel**: model to compute fuel consumption
+ **kinematic**: a utility library to access WRAP data
+ **phase**: a wrapper around segment, providing identification of all flight phases=

## Example - Use of thrust library:

Compute fuel flow:

```python
from openap import  coeff,thrust

actype = 'A320'
self.coeff = coeff.Coefficient()

# populate fuel flow model
es = self.coeff.acs_fixwing[actype]['engines']
e = es[list(es.keys())[0]]
 
 """Compute fuel flow based on engine icao fuel flow model
  Args:
        thrust_ratio (1D-array): thrust ratio between 0 and 1
        n_engines (1D-array): number of engines on the aircraft
        ff_idl (1D-array): fuel flow - idle thrust
        ff_app (1D-array): fuel flow - approach
        ff_co (1D-array): fuel flow - climb out
        ff_to (1D-array): fuel flow - takeoff

    Returns:
        list of coeff: [a, b, c], fuel flow calc: ax^2 + bx + c
    """
   
coeff_a, coeff_b, coeff_c = thrust.compute_eng_ff_coeff(e['ff_idl'], e['ff_app'], e['ff_co'], e['ff_to'])

# ----- compute duel flow -----
self.fuelflow = engnum * (coeff_a * self.thrustratio**2  + coeff_b * self.thrustratio + ff_coeff_c)
```


# Examples

## Get the aircraft and engine data:

```python
from openap import prop

aircraft = prop.aircraft('A320')
engine = prop.engine('CFM56-5B4')

print(aircraft[’wing’][’span’])
print(engine[’max_thrust’])
```
## Compute maximum aircraft engine thrust:

```python
from openap import Thrust

thrust = Thrust(ac='A320', eng='CFM56-5B4')

T = thrust.takeoff(tas=100, alt=0)
T = thrust.climb(tas=200, alt=20000, roc=1000)
T = thrust.cruise(tas=230, alt=32000)
```
where the inputs of the function are true airspeed (in knots), altitude (in feet), and rate of climb
(in feet/minute). The outputs are maximum thrust forces (in Newton).

## Compute the aircraft drag:

```python
from openap import Drag

drag = Drag(ac='A320')

D = drag.clean(mass=60000, tas=200, alt=20000, path_angle=5)
D = drag.nonclean(mass=60000, tas=150, alt=100, flap_angle=20,
                  path_angle=10, landing_gear=True)
```
the inputs of this functions are mass (in kilogram), true airspeed (in knots), and altitude (in feet).
The outputs are drag force (in Newton).


## Compute the fuel flow:

```python
from openap import FuelFlow

ff = FuelFlow(ac='A320', eng='CFM56-5B4')

FF = ff.at_thrust(thr=50000, alt=30000)
FF = ff.takeoff(tas=100, alt=0, throttle=1)
FF = ff.enroute(mass=60000, tas=200, alt=20000, path_angle=3)
FF = ff.enroute(mass=60000, tas=230, alt=32000, path_angle=0)
```
the inputs of this functions are thrust (in Newton), mass (in kilogram), true airspeed (in knots),
altitude (in feet), flight path angle (in degrees), and throttle setting (between 0 and 1).

## Inferring flight phase:

```python
from openap import FlightPhase
FP = FlightPhase()
FP.set_trajectory(ts, alt, spd, roc)
labels = FP.phaselabel() # produce the phase label for each data point
indices = FP.flight_phase_indices() # return the set of indices each phase starts
```

where we first set the trajectory data. The last two functions produce the flight phase labels, and
the indices of the data point when a different flight phase starts.

## Accessing the WRAP parameters:

```python
from openap import WRAP

wrap = WRAP(ac='A320')

param = wrap.takeoff_speed()
param = wrap.takeoff_distance()
param = wrap.takeoff_acceleration()
param = wrap.initclimb_vcas()
param = wrap.initclimb_vs()
param = wrap.climb_range()
param = wrap.climb_const_vcas()
param = wrap.climb_const_mach()
param = wrap.climb_cross_alt_concas()
param = wrap.climb_cross_alt_conmach()
param = wrap.climb_vs_pre_concas()
param = wrap.climb_vs_concas()
param = wrap.climb_vs_conmach()
param = wrap.cruise_range()
param = wrap.cruise_alt()
param = wrap.cruise_init_alt()
param = wrap.cruise_mach()
param = wrap.descent_range()
param = wrap.descent_const_mach()
param = wrap.descent_const_vcas()
param = wrap.descent_cross_alt_conmach()
param = wrap.descent_cross_alt_concas()
param = wrap.descent_vs_conmach()
param = wrap.descent_vs_concas()
param = wrap.descent_vs_post_concas()
param = wrap.finalapp_vcas()
param = wrap.finalapp_vs()
param = wrap.landing_speed()
param = wrap.landing_distance()
param = wrap.landing_acceleration()
```

# Example data

## Aircraft property data structure

```yml
aircraft: Airbus A320
fuselage:
length: 37.57
height: 4.14
width: 3.95
wing:
area: 124
span: 35.8
mac: 4.29
sweep: 25
t/c: null
flaps:
type: single-slotted
area: 21.1
bf/b: 0.780
limits:
MTOW: 78000
MLW: 66000
OEW: 42600
MFC: 24210
MMO: 0.82
ceiling: 12500
cruise:
height: 11000
mach: 0.78
engine:
type: turbofan
mount: wing
number: 2
default: CFM56-5A3
options:
A320-111: CFM56-5-A1
A320-211: CFM56-5-A1
A320-212: CFM56-5A3
```

## Drag polar data structure

```yml
aircraft: Airbus A320
cd0:
clean: 0.018
initclimb: 0.020
finalapp: 0.024
k:
clean: 0.039
initclimb: 0.036
finalapp: 0.034
e:
clean: 0.798
initclimb: 0.850
finalapp: 0.902
gears: 0.017
mach_crit: 0.632
```