# Dynamic Arrays
Aircraft state information in Bluesky is vectorized as much as possible. This means that many arrays exist that contain aircraft parameters. Examples of these parameters are the aircraft name, speed and fuel consumption. At the moment of writing, Bluesky contains over 100 different state parameters. 

Let's say that a simulation contains 42 different aircraft at a given time. This means that now over 100 arrays of length 42 exist.

Whenever a new aircraft is [created](CRE), the initial values of the aircraft should be appended to all state vectors. When an aircraft is [removed](DEL) from the simulation, its index should be found and all the state values should be removed from the arrays.  When the simulation is [reset](RESET), all 