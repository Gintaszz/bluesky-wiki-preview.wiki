Let's start by creating an aircraft. To do this, we can enter the command CRE in the command line. We enter "HELP CRE" to get information about CRE. (For info about HELP: [[Getting Help]]).

We see the result in the Text Output:

> HELP CRE
>
> CRE acid, type, lat, lon, hdg, alt, spd
>
> Create an aircraft

This means that we need to supply 7 arguments in addition to CRE, if we want to create an aircraft. These are the aircraft identifier string, type, coordinates and speed vector. (Find more information about [[CRE]] here.) 

Let's create an aircraft, flying above the North Sea, to the south. We enter in the Command Line:
> CRE KL001 B737 52 3 180 FL100 300

![Create](images/bluesky_create_aircraft.png)

This command is good to build our aircraft, with the following settings:
* Identifier KL001
* Type Boeing 737
* Latitude 52
* Longitude
* Heading 180 (to the south)
* Flight Level 100
* Velocity 300 kts

The result of this command is to build our aircraft. We will see a green pointer icon, representing the aircraft and flying to the south:

![Create](images/bluesky_create_aircraft_output.png)

Now, we also see that the simulation time starts running (parameter **t** in the Simulation State view). 