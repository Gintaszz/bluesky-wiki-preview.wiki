# BlueSky TrafScript commands
BlueSky gives complete control over the simulation through its own 'scripting language' called [TrafScript](https://www.researchgate.net/profile/Jacco_Hoekstra2/publication/304490055_BlueSky_ATC_Simulator_Project_an_Open_Data_and_Open_Source_Approach/links/5771118408ae6219474a345d.pdf). The provided commands can be used in four ways:

* In scenario files. These consist of a time-stamped list of TrafScript commands, which together can be run as a complete scenario.
* For network communication to/from BlueSky. BlueSky can be connected over TCP to send it simulation commands.
* Directly in the interface. The BlueSky interface has a command line, that can be used to interact with the simulation using TrafScript commands.
* In a plugin, to control the simulation from inside the plugin.

## Command arguments
Bluesky supports different types of argument formats. Follow the hyperlinks to learn about the different options for each argument type.

* [[Aircraft ID]]
* [[Aircraft speed|Speed]]
* [[Altitude]]
* [[Heading]]
* [[Coordinates|Coordinates]]
* [[Booleans]]
* [[Time|Entertime]]

## Command reference
This page gives a complete overview of the commands available in BlueSky. Commands marked *(GUI)* are handled by the graphical client and only affect your own screen. Below the main table are the synonyms, the commands added by plugins, and commands that have been removed.

| Command       | Description
|---------------|-------------------------------------------------------------------------
| [[ADDNODES]]  | Add a simulation instance/node
| [[ADDVISUAL]] | Add a render object *(GUI)*
| [[ADDWAYPOINTS]]| Add multiple waypoints at once
| [[ADDWPT]]    | Add a waypoint to route of aircraft.
| [[ADDWPTMODE]]| Changes the type of waypoints added with the ADDWPT command, and other parameters.
| [[AFTER]]     | After waypoint, add a waypoint to route of aircraft
| [[AIRWAY]]    | Airway information
| [[ALT]]       | Altitude command
| [[AREA]]      | Define deletion area (aircraft leaving the area are deleted)
| [[AT]]        | Edit, delete or show alt/speed constraints at a waypoint or add any command lines to be issued when passing this waypoint in the flight plan
| [[ATALT]]     | When an aircraft reaches a given altitude, execute the given command
| [[ATDIST]]    | When an aircraft reaches a certain distance to a position, execute the given command
| [[ATSPD]]     | When an aircraft reaches a given speed (CAS), execute the given command
| [[BANK]]      | Set bank angle limit in degrees of vehicle to be used by autopilot
| [[BATCH]]     | Start a scenario file as batch simulation
| [[BEFORE]]    | Insert a waypoint before another waypoint
| [[BENCHMARK]] | Run benchmark
| [[BLUESKY]]   | Easter egg
| [[BOX]]       | Define a box-shaped area
| [[CALC]]      | Simple in-line math calculator
| [[CASMACHTHR]]| Changes the threshold at which a velocity value is taken as a Mach number instead of CAS [kts].
| [[CD]]        | Change scenario folder
| [[CDMETHOD]]  | Set conflict detection method
| [[CIRCLE]]    | Define a circle-shaped area
| [[CLRCRECMD]] | Clear CRECMD list
| [[COLOUR]]    | Colour an aircraft or graphical object (area,line, etc.)
| [[CONFLOG]]   | Conflict logger
| [[CRE]]       | Create an aircraft
| [[CRECMD]]    | Add a command to the list of commands to be issued for each aircraft immediately after creation
| [[CRECONFS]]  | Create an aircraft that is in conflict with an existing aircraft
| [[CRELOG]]    | Create a data logger
| [[CRUISESPD]] | Set the cruise speed
| [[DATAFEED]]  | ADS-B data feed
| [[DATE]]      | Set the simulation date and time
| [[DEFWPT]]    | Define a waypoint only for this run
| [[DEL]]       | Delete command
| [[DELAY]]     | Delay a command by a specified time
| [[DELRTE]]    | Delete the complete route/dest/orig
| [[DELWPT]]    | Delete a waypoint from a route
| [[DEST]]      | Set destination airport
| [[DIRECT]]    | Go direct to specified waypoint in route
| [[DIST]]      | Distance and direction calculation between two coordinates positions
| [[DOC]]       | Show the documentation window for a command
| [[DT]]        | Set simulation time step
| [[DTLOOK]]    | Set lookahead time in seconds for conflict detection
| [[DTMULT]]    | Set multiplication factor for fast-time simulation
| [[DTNOLOOK]]  | Set interval for conflict detection
| [[DUMPRTE]]   | Write route to output
| [[ECHO]]      | Show a text in the command window
| [[ENG]]       | Specify a different engine type
| [[EXP]]       | Define the experiment area
| [[FF]]        | Fast forward the simulation
| [[FILTERALT]] | Altitude filter *(GUI)*
| [[FIXDT]]     | Legacy command for TMX compatibility
| [[FLSTLOG]]   | Flight statistics logger
| [[FTRINTENT]] | FTR intent criterion
| [[GETWIND]]   | Get wind at a specified position
| [[GROUP]]     | Define a group of aircraft
| [[HDG]]       | Heading command
| [[HELP]]      | Show help on a command, or write the help of all commands to a file
| [[HOLD]]      | Pause the simulation
| [[IC]]        | Load a scenario file (initial condition); IC IC reloads the current scenario
| [[IMPLEMENTATION]]| Select an alternative implementation for a replaceable BlueSky class
| [[IMPORT]]    | Import third-party scenario data
| [[INFO]]      | Info window *(GUI)*
| [[INSEDIT]]   | Insert text in edit line in command window
| [[INSIDE]]    | Set a reference area
| [[LABEL]]     | Show/hide aircraft labels *(GUI)*
| [[LEGEND]]    | Add a legend to a plot
| [[LINE]]      | Draw a line on the radar screen
| [[LISTRTE]]   | Show the FMS flight plan of an aircraft: route waypoints incl. altitude and speed constraints (5 per page)
| [[LNAV]]      | LNAV switch for autopilot
| [[LSVAR]]     | Inspect a variable
| [[MAGVAR]]    | Get magnetic variation/declination at position
| [[MAKEDOC]]   | Generate documentation templates
| [[MCRE]]      | Multiple random create of _n_ aircraft in current view
| [[MOVE]]      | Move an aircraft to a new position
| [[NEAR]]      | Set a reference position
| [[NOISE]]     | Turbulence/noise switch
| [[NORESO]]    | Add or remove aircraft that nobody will avoid
| [[OP]]        | Start simulation or continue after pause
| [[ORIG]]      | Set origin airport of aircraft
| [[PAN]]       | Move view to a location *(GUI)*
| [[PCALL]]     | Call commands in another scenario file
| [[PERF]]      | Select a performance model (OpenAP, Legacy, BADA)
| [[PERFSTATS]] | Show performance parameters
| [[PLOT]]      | Plot a variable
| [[PLUGINS]]   | List all plugins, load a plugin, or remove a loaded plugin.
| [[POLY]]      | Define a polygon-shaped area
| [[POLYALT]]   | Define a polygon-shaped area in 3D
| [[POLYLINE]]  | Draw a multi-segment line
| [[POS]]       | Get info on an aircraft, airport or waypoint
| [[PRIORULES]] | Define priority rules for conflict resolution
| [[QUIT]]      | Quit program/Stop simulation
| [[REALTIME]]  | Real-time mode
| [[RESET]]     | Reset simulation
| [[RESNAV]]    | Resume navigation method
| [[RESO]]      | Set resolution method
| [[RESOOFF]]   | Add or remove aircraft that will not avoid anybody else
| [[RFACH]]     | Set resolution factor horizontal
| [[RFACV]]     | Set resolution factor vertical
| [[RMETHH]]    | Set resolution method to be used horizontally
| [[RMETHV]]    | Set resolution method to be used vertically
| [[RSZONEDH]]  | Set half of vertical dimension of resolution zone in ft
| [[RSZONER]]   | Set horizontal radius of resolution zone in nm
| [[RTA]]       | Set required time of arrival (RTA) at a waypoint in the route of an aircraft
| [[SAVEIC]]    | Save current situation as IC
| [[SCENARIO]]  | Set the scenario name
| [[SCHEDULE]]  | Define a time when a command is executed
| [[SEED]]      | Set seed for all functions using a randomizer
| [[SHOWAPT]]   | Show/hide airports *(GUI)*
| [[SHOWCOAST]] | Show/hide coastlines *(GUI)*
| [[SHOWMAP]]   | Show/hide the satellite background map *(GUI)*
| [[SHOWPOLY]]  | Show/hide areas and polygons *(GUI)*
| [[SHOWPZ]]    | Show/hide the protected zones (separation circles) around aircraft *(GUI)*
| [[SHOWTRAF]]  | Show/hide all aircraft *(GUI)*
| [[SHOWWPT]]   | Show/hide waypoints *(GUI)*
| [[SPD]]       | Speed command
| [[SSD]]       | Show conflict prevention display *(GUI)*
| [[STACKAT]]   | Send a command to a specific node
| [[SWRAD]]     | Switch on/off elements and background of map/radar view *(GUI)*
| [[SWTOC]]     | Switch on/off top of climb logic in VNAV autopilot
| [[SWTOD]]     | Switch on/off top of descent logic in VNAV autopilot
| [[TAXI]]      | Switch on/off ground/low altitude mode, prevents auto-delete at 1500 ft
| [[THR]]       | Set throttle setting or throttle AUTO(=default)
| [[TIME]]      | Set simulated clock time
| [[TMX]]       | Unsupported TMX commands
| [[TRAIL]]     | Toggle aircraft trails on/off
| [[UNGROUP]]   | Remove aircraft from a group
| [[VISUAL]]    | Select a visualisation *(GUI)*
| [[VNAV]]      | Switch on/off VNAV mode, the vertical FMS mode
| [[VS]]        | Vertical speed command
| [[WIND]]      | Define a wind vector as part of the 2D or 3D wind field
| [[WITHAC]]    | Set a reference aircraft
| [[ZONEDH]]    | Set half of the vertical protected zone dimensions in ft
| [[ZONER]]     | Set the radius of the horizontal protected zone dimensions in nm
| [[ZOOM]]      | Zoom display in/out, you can also use +++ or ----- *(GUI)*

## Synonyms
Many commands can also be called by another name:

Synonym | Original command | Description
--------|------------------|------------
? | [[HELP]] | Show help on a command, or write the help of all commands to a file
ADDVIS | [[ADDVISUAL]] | Add a render object
AIRPORT | [[POS]] | Get info on an aircraft, airport or waypoint
AIRWAYS | [[AIRWAY]] | Airway information
ASAS | [[CDMETHOD]] | Set conflict detection method
AWY | [[POS]] | Get info on an aircraft, airport or waypoint
BANKLIM | [[BANK]] | Set bank angle limit in degrees of vehicle to be used by autopilot
CALL | [[PCALL]] | Call commands in another scenario file
CHDIR | [[CD]] | Change scenario folder
CLOSE | [[QUIT]] | Quit program/Stop simulation
COL | [[COLOUR]] | Colour an aircraft or graphical object (area,line, etc.)
COLOR | [[COLOUR]] | Colour an aircraft or graphical object (area,line, etc.)
CONTINUE | [[OP]] | Start simulation or continue after pause
CREATE | [[CRE]] | Create an aircraft
DCT | [[DIRECT]] | Go direct to specified waypoint in route
DEBUG | [[CALC]] | Simple in-line math calculator
DELETE | [[DEL]] | Delete command
DELROUTE | [[DELRTE]] | Delete the complete route/dest/orig
DELWP | [[DELWPT]] | Delete a waypoint from a route
DHPZ | [[ZONEDH]] | Set half of the vertical protected zone dimensions in ft
DIRECTTO | [[DIRECT]] | Go direct to specified waypoint in route
DIRTO | [[DIRECT]] | Go direct to specified waypoint in route
END | [[QUIT]] | Quit program/Stop simulation
EXIT | [[QUIT]] | Quit program/Stop simulation
FWD | [[FF]] | Fast forward the simulation
HEADING | [[HDG]] | Heading command
HRESOFAC | [[RFACH]] | Set resolution factor horizontal
HRFAC | [[RFACH]] | Set resolution factor horizontal
IMPL | [[IMPLEMENTATION]] | Select an alternative implementation for a replaceable BlueSky class
IMPLEMENT | [[IMPLEMENTATION]] | Select an alternative implementation for a replaceable BlueSky class
LINES | [[POLYLINE]] | Draw a multi-segment line
LOAD | [[IC]] | Load a scenario file (initial condition); IC IC reloads the current scenario
MAGDEC | [[MAGVAR]] | Get magnetic variation/declination at position
MAGDECL | [[MAGVAR]] | Get magnetic variation/declination at position
OPEN | [[IC]] | Load a scenario file (initial condition); IC IC reloads the current scenario
PAUSE | [[HOLD]] | Pause the simulation
PERFDATA | [[PERFSTATS]] | Show performance parameters
PERFINFO | [[PERFSTATS]] | Show performance parameters
PLUG-IN | [[PLUGINS]] | List all plugins, load a plugin, or remove a loaded plugin.
PLUG-INS | [[PLUGINS]] | List all plugins, load a plugin, or remove a loaded plugin.
PLUGIN | [[PLUGINS]] | List all plugins, load a plugin, or remove a loaded plugin.
POLYGON | [[POLY]] | Define a polygon-shaped area
POLYLINES | [[POLYLINE]] | Draw a multi-segment line
PZDH | [[ZONEDH]] | Set half of the vertical protected zone dimensions in ft
PZHEIGHT | [[ZONEDH]] | Set half of the vertical protected zone dimensions in ft
PZR | [[ZONER]] | Set the radius of the horizontal protected zone dimensions in nm
PZRADIUS | [[ZONER]] | Set the radius of the horizontal protected zone dimensions in nm
Q | [[QUIT]] | Quit program/Stop simulation
RESOFACH | [[RFACH]] | Set resolution factor horizontal
RESOFACV | [[RFACV]] | Set resolution factor vertical
RESOZONEDH | [[RSZONEDH]] | Set half of vertical dimension of resolution zone in ft
RESOZONER | [[RSZONER]] | Set horizontal radius of resolution zone in nm
RPZ | [[ZONER]] | Set the radius of the horizontal protected zone dimensions in nm
RT | [[REALTIME]] | Real-time mode
RTF | [[DTMULT]] | Set multiplication factor for fast-time simulation
RUN | [[OP]] | Start simulation or continue after pause
RUNWAYS | [[POS]] | Get info on an aircraft, airport or waypoint
SCEN | [[SCENARIO]] | Set the scenario name
SIMPLUGIN | [[PLUGINS]] | List all plugins, load a plugin, or remove a loaded plugin.
SPEED | [[SPD]] | Speed command
START | [[OP]] | Start simulation or continue after pause
STOP | [[QUIT]] | Quit program/Stop simulation
TRAILS | [[TRAIL]] | Toggle aircraft trails on/off
TURN | [[HDG]] | Heading command
VAR | [[MAGVAR]] | Get magnetic variation/declination at position
VIS | [[VISUAL]] | Select a visualisation
WITH | [[WITHAC]] | Set a reference aircraft
WPTYPE | [[ADDWPT]] | Add a waypoint to route of aircraft.

The [[TMX]] command lists names from the NLR TMX simulator that are accepted for compatibility but not implemented.

## Plugin commands
These commands become available after loading the corresponding plugin with `PLUGINS LOAD name` (see [[PLUGINS]]), or by adding it to `enabled_plugins` in `settings.cfg`.

| Command       | Plugin        | Description
|---------------|---------------|------------------------------------------------------
| DELGEOFENCE   | GEOFENCE      | Delete a geofence
| DELGEOVECTOR  | GEOVECTOR     | Remove geovector from the area
| DRAWGEOFENCE  | GEOFENCE      | Draw all geofences
| GEOFENCE      | GEOFENCE      | Create a new geofence from the stack
| GEOVECTOR     | GEOVECTOR     | Define a geovector for an area defined with the BOX,POLY(ALT) area commands
| ILSGATE       | ILSGATE       | Define an ILS approach area for a given runway
| LOADGEOFENCES | GEOFENCE      | Load a geofence file
| LOADGEOJSON   | GEOFENCE      | Load geofences from a GeoJSON file
| METRICS       | METRICS       | Calculate a set of metrics within specified sectors
| MLSTEP        | MLCONTROL     | Simulate one MLCONTROL time interval
| OCCUPANCYLOG  | SECTORCOUNT   | OCCUPANCYLOG data logging on
| PASSENGERS    | EXAMPLE       | Set the number of passengers on aircraft 'acid' to 'count'
| SAVEGEOFENCES | GEOFENCE      | Save the current loaded geofences
| SECTORCOUNT   | SECTORCOUNT   | Add/remove/list sectors for occupancy count
| SYN           | SYNTHETIC     | Generate synthetic conflict geometries
| TRAFGEN       | TRAFGEN       | CONTEST command

## Removed commands
The following commands appear in older documentation or scenario files but no longer exist in BlueSky:

| Command | Notes
|---------|------
| ND      | Navigation display; use `ADDVISUAL objname ND` to add render objects to a navigation display
| [[SYMBOL]] | Toggle aircraft symbol; use [[LABEL]], [[SHOWTRAF]] or [[SWRAD]] instead
