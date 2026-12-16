This tutorial shows you how to give an aircraft a route (a flight plan) from Amsterdam to Paris, change it, and let the aircraft fly it.

![The finished route of KL001](images/flightplan_route.png)

## Create an aircraft
Start BlueSky and create an aircraft:

    CRE KL001, B737, 52, 4, 180, 2000, 220

This creates a Boeing 737 with call sign KL001 at 52°N 4°E (over the sea, west of Amsterdam), with heading 180, at 2000 ft and 220 kts. See [[CRE]] for all options.

Tell the aircraft to climb to FL100 with a speed of 250 kts, and then freeze the simulation, so that you can enter the route at your leisure:

    KL001 ALT FL100
    KL001 SPD 250
    HOLD

## Destination and origin
Now you can start entering a route into the Flight Management System (FMS) of this aircraft. First enter the destination, using the ICAO code of the airport, Paris Charles de Gaulle:

    KL001 DEST LFPG

If you started the simulation now (`OP`), the aircraft would fly to the destination along the great circle, the shortest route. Optionally, you can also enter the origin, Amsterdam. Use one of these forms, with or without a runway:

    KL001 ORIG EHAM
    KL001 ORIG EHAM/RW06

The origin is only used as the first point of the route; it doesn't move the aircraft.

[[DEST]] switches on the LNAV and VNAV modes of the autopilot (see below), so the aircraft now follows the FMS instead of the heading and altitude you gave it. Because the route has no altitude constraints yet, it stays at its current altitude for now: the climb to FL100 is cancelled.

To see the route on the map, type `POS KL001`. Only the route of one aircraft is shown at a time. [[LISTRTE]] shows the route as text:

    LISTRTE KL001

## Add waypoints
Now give the aircraft an actual route with [[ADDWPT]]. The syntax is:

    ADDWPT acid, wpname/position, [alt], [spd], [afterwp]

The aircraft id and the command can also be given in reversed order (`KL001 ADDWPT ...`), as with all commands that take an aircraft id, except CRE. The altitude, speed and afterwp arguments are optional. If you give only a speed constraint, use two commas between the waypoint and the speed.

The altitude is reached as soon as other altitude constraints allow it for climbs, and is left as late as possible for descents (standard top of climb / top of descent logic for airliners). The speed is applied when the aircraft passes the waypoint: from there on it flies at that speed, until the next waypoint with a speed constraint.

For the waypoint you can also give a latitude and longitude, for example by clicking on the map. Positions can also be typed in degrees, minutes and seconds, like this: `52'16'13,004'15'40` (North and East are positive).

Add a route, using several different forms:

    KL001 ADDWPT TOLEN
    KL001 ADDWPT EBBR, FL100, 250
    KL001 ADDWPT 50.3, 4.49
    KL001 ADDWPT LFAF,, 280
    KL001 ADDWPT BSN FL200

A waypoint at a latitude/longitude gets a name made of the call sign and a three-digit number, here `KL001001`. You can use this name like any other waypoint name.

By default, waypoints are added at the end of the route, before the destination. Use [[AFTER]] to insert a waypoint after another one:

    KL001 AFTER LFAF ADDWPT LFAH

The waypoint to insert after can also be given as the last argument of ADDWPT, after the (empty) altitude and speed:

    KL001 ADDWPT LFJS, , , LFAH

Remove a waypoint with [[DELWPT]]:

    KL001 DELWPT LFJS

Type `LISTRTE KL001` to check the route. It shows the first seven waypoints; `LISTRTE KL001 1` shows the next page (pages are numbered from 0). The active waypoint, the one the aircraft is flying to, is marked with `*`:

     EHAM/RW06 : 0/220[orig]
    *TOLEN : -----/---[C]
     EBBR : FL100/250[C]
     KL001001 : -----/---[C]
     LFAF : -----/280[C]
     LFAH : -----/---[C]
     BSN : FL200/---[C]

## Altitude and speed constraints
The [[AT]] command shows, sets or removes the constraints of a waypoint in the route. Look at the constraints of EBBR:

    KL001 AT EBBR

    EBBR : FL100/250

Give TOLEN an altitude and a speed constraint:

    KL001 AT TOLEN ALT FL070
    KL001 AT TOLEN SPD 240

Other forms of the AT command, which you don't need now:

|Command|Effect|
|---|---|
|`KL001 AT TOLEN FL070/----`|Set the altitude and remove the speed constraint|
|`KL001 AT TOLEN ----/----`|Remove both constraints|
|`KL001 AT EBBR DEL ALT`|Remove the altitude constraint (`DEL SPD` for the speed)|

**Note:** The form `KL001 AT TOLEN FL070/240`, with an altitude and a speed in one go, stores a wrong altitude in BlueSky 1.1. Set the altitude and the speed with separate commands, as above.

## LNAV and VNAV
To make the aircraft follow the route, the autopilot must be coupled to the FMS:

* [[LNAV]] (lateral navigation) makes the aircraft steer along the route.
* [[VNAV]] (vertical navigation) makes it follow the altitude and speed constraints of the route.

VNAV can only be active when LNAV is on as well, so switch LNAV on first:

    KL001 LNAV ON
    KL001 VNAV ON

[[DEST]] and [[ADDWPT]] already switched LNAV and VNAV on, but only for the altitude: `VNAV ON` also makes the aircraft follow the speed constraints.

Autopilot commands switch these modes off again:

* An altitude command (`KL001 ALT FL380`) switches VNAV off: the aircraft goes to the new altitude and no longer follows the altitude constraints.
* A speed command (`KL001 SPD 250`) leaves VNAV on for the altitude, but the speed constraints are no longer followed.
* `KL001 VNAV OFF` switches VNAV off completely.
* A heading command (`KL001 HDG 90`) switches LNAV off (and so VNAV as well), and the aircraft flies the selected heading. `KL001 LNAV OFF` does the same, but keeps the current heading.

## Fly the route
Now run the simulation, in fast-time with [[FF]]:

    OP
    FF

KL001 climbs to FL070 for TOLEN, to FL100 for EBBR and then to FL200, and descends towards Paris after BSN. The flight takes about 45 minutes of simulated time. Press `HOLD` (or the Hold button) to stop fast-time.

During the flight, [[DIRECT]] changes which waypoint is active, so the aircraft skips the waypoints before it:

    KL001 DIRECT LFAH

BlueSky doesn't simulate the landing: when KL001 reaches Paris it descends to the ground and keeps flying straight ahead, until you delete it with `DEL KL001`.

To delete the complete route, use [[DELRTE]]:

    DELRTE KL001

## Load the finished route
The scenario file [flightplan.scn](scenarios/tutorial/flightplan.scn) contains the finished route of this tutorial. Save it in your BlueSky `scenario` folder and load it with:

    IC flightplan.scn

## Useful tools
* [[DIST]] gives the direction and distance from the first position to the second: `DIST KL001, EHAM`.
* [[CALC]] is a calculator: `CALC 60*nm` gives the length of 60 nautical miles in metres.
