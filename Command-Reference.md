# BlueSky TrafScript commands
BlueSky gives complete control over the simulation through its own 'scripting language' called [TrafScript](https://www.researchgate.net/profile/Jacco_Hoekstra2/publication/304490055_BlueSky_ATC_Simulator_Project_an_Open_Data_and_Open_Source_Approach/links/5771118408ae6219474a345d.pdf). The provided commands can be used in three ways:

* In scenario files. These consist of a time-stamped list of TrafScript commands, which together can be run as a complete scenario.
* For network communication to/from BlueSky. BlueSky can be connected over TCP to send it simulation commands.
* Directly in the interface. The BlueSky interface has a command line, that can be used to interact with the simulation using TrafScript commands.

## Command reference
This page gives a complete overview of the available commands in the following table. Below it is a table that lists the commands that have synonyms.

| Command   | Description                                                             | Usage                                                                                                          |
|-----------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| [[ADDNODES|Simulation control#addnodes-add-nodes]]  | Add a simulation instance/node                                          | ADDNODES number                                                                                                |
| ADDWPT    | Add a waypoint to route of aircraft (FMS)                               | ADDWPT acid, (wpname/lat,lon),[alt,spd,afterwp]                                                                |
| AFTER     | After waypoint, add a waypoint to route of aircraft (FMS)               | acid AFTER afterwp ADDWPT (wpname/lat,lon),[alt,spd]                                                           |
| ALT       | Altitude command (autopilot)                                            | ALT acid, alt, [vspd]                                                                                          |
| AREA      | Define experiment area (area of interest)                               | AREA Shapename/OFF or AREA lat,lon,lat,lon,[top,bottom]                                                        |
| ASAS      | Airborne Separation Assurance System switch                             | ASAS ON/OFF                                                                                                    |
| AT        | Edit, delete or show spd/alt constraints at a waypoint in the route     | acid AT wpname [DEL] SPD/ALT [spd/alt]                                                                         |
| [[BATCH|Simulation control#batch-batch-operation]]     | Start a scenario file as batch simulation                               | BATCH filename                                                                                                 |
| [[BENCHMARK|Simulation control#benchmark-run-benchmark]] | Run benchmark                                                           | BENCHMARK [scenfile,time]                                                                                      |
| BOX       | Define a box-shaped area                                                | BOX name,lat,lon,lat,lon,[top,bottom]                                                                          |
| CALC      | Simple in-line math calculator, evaluates expression                    | CALC expression                                                                                                |
| CDMETHOD  | Set conflict detection method                                           | CDMETHOD [method]                                                                                              |
| CIRCLE    | Define a circle-shaped area                                             | CIRCLE name,lat,lon,radius,[top,bottom]                                                                        |
| CRE       | Create an aircraft                                                      | CRE acid,type,lat,lon,hdg,alt,spd                                                                              |
| DATAFEED  | Select an ADS-B data source for traffic                                 | DATAFEED [ON/OFF]                                                                                              |
| DEFWPT    | Define a waypoint only for this scenario/run                            | DEFWPT wpname,[lat,lon,type,refapt,countrycode]                                                                |
| DEL       | Delete command (aircraft, wind, area)                                   | DEL acid/WIND/shape                                                                                            |
| DELRTE    | Delete for this a/c the complete route/dest/orig (FMS)                  | DELRTE acid                                                                                                    |
| DELWPT    | Delete a waypoint from a route (FMS)                                    | DELWPT acid,wpname                                                                                             |
| DEST      | Set destination of aircraft, aircraft wil fly to this airport           | DEST acid, latlon/airport                                                                                      |
| DIRECT    | Go direct to specified waypoint in route (FMS)                          | DIRECT acid wpname                                                                                             |
| DIST      | Distance and direction calculation between two positions                | DIST lat0, lon0, lat1, lon1                                                                                    |
| [[DT|Simulation control#dt-dt]]        | Set simulation time step                                                | DT dt                                                                                                          |
| DTLOOK    | Set lookahead time in seconds for conflict detection                    | DTLOOK [time]                                                                                                  |
| [[DTMULT|Simulation control#dtmult-dt-multiplier]]    | Sel multiplication factor for fast-time simulation                      | DTMULT multiplier                                                                                              |
| DTNOLOOK  | Set interval for conflict detection                                     | DTNOLOOK [time]                                                                                                |
| DUMPRTE   | Write route to output/routelog.txt                                      | DUMPRTE acid                                                                                                   |
| ECHO      | Show a text in command window for user to read                          | ECHO txt                                                                                                       |
| ENG       | Specify a different engine type                                         | ENG acid,[engine_id]                                                                                           |
| [[FF|Simulation control#ff-fast-time]]        | Fast forward the simulation                                             | FF [tend]                                                                                                      |
| [[FIXDT|Simulation control#fixdt-set-fixed-timestep]]     | Fix the time step                                                       | FIXDT ON/OFF [tend]                                                                                            |
| GETWIND   | Get wind at a specified position (and optionally at altitude)           | GETWIND lat,lon,[alt]                                                                                          |
| HDG       | Heading command (autopilot)                                             | HDG acid,hdg (deg,True)                                                                                        |
| HELP      | Show help on a command, show pdf or write list of commands to file      | HELP [command]/pdf/ >filename                                                                                  |
| [[HOLD|Simulation control#hold-hold]]      | Pause(hold) simulation                                                  | HOLD                                                                                                           |
| [[IC|Simulation control#ic-initial-condition]]        | Initial condition: (re)start simulation and open scenario file          | IC [IC/filename]                                                                                               |
| INSEDIT   | Insert text op edit line in command window                              | INSEDIT txt                                                                                                    |
| INSTLOG   | INSTLOG data logging on                                                 | INSTLOG ON/OFF,[dt] or LISTVARS or SELECTVARS var1,...,varn                                                    |
| LINE      | Draw a line on the radar screen                                         | LINE name,lat,lon,lat,lon                                                                                      |
| LISTRTE   | Show list of route in window per page of 5 waypoints                    | LISTRTE acid, [pagenr]                                                                                         |
| LNAV      | LNAV (lateral FMS mode) switch for autopilot                            | LNAV acid,[ON/OFF]                                                                                             |
| MCRE      | Multiple random create of n aircraft in current view                    | MCRE n, [type/*, alt/*, spd/*, dest/*]                                                                         |
| METRIC    | Complexity metrics module                                               | METRIC OFF/0/1/2, [dt]                                                                                         |
| MOVE      | Move an aircraft to a new position                                      | MOVE acid,lat,lon,[alt,hdg,spd,vspd]                                                                           |
| ND        | Show navigation display with CDTI                                       | ND acid                                                                                                        |
| NOISE     | Turbulence/noise switch                                                 | NOISE [ON/OFF]                                                                                                 |
| NOM       | Set nominal acceleration for this aircraft (perf model)                 | NOM acid                                                                                                       |
| NORESO    | Switch off conflict resolution for this aircraft                        | NORESO [acid]                                                                                                  |
| [[OP|Simulation control#op-operate]]        | Start/Run simulation or continue after pause                            | OP                                                                                                             |
| ORIG      | Set origin airport of aircraft                                          | ORIG acid, latlon/airport                                                                                      |
| PAN       | Pan screen (move view) to a waypoint, direction or aircraft             | PAN latlon/acid/airport/waypoint/LEFT/RIGHT/ABOVE/DOWN                                                         |
| [[PCALL|Simulation control#pcall-process-call]]     | Call commands in another scenario file                                  | PCALL filename [REL/ABS]                                                                                       |
| POLY      | Define a polygon-shaped area                                            | POLY name,lat,lon,lat,lon, ...                                                                                 |
| POLYALT   | Define a polygon-shaped area in 3D: between two altitudes               | POLY name,top,bottom,lat,lon,lat,lon, ...                                                                      |
| POS       | Get info on aircraft                                                    | POS acid                                                                                                       |
| PRIORULES | Define priority rules (right of way) for conflict resolution            | PRIORULES [ON/OFF PRIOCODE]                                                                                    |
| [[QUIT|Simulation control#quit-quit]]      | Quit program/Stop simulation                                            | QUIT                                                                                                           |
| [[RESET|Simulation control#reset-reset]]     | Reset simulation                                                        | RESET                                                                                                          |
| RESO      | Set resolution method                                                   | RESO [method]                                                                                                  |
| RESOOFF   | Switch for conflict resolution module                                   | RESOOFF [acid]                                                                                                 |
| RFACH     | Set resolution factor horizontal (to add a margin)                      | RFACH [factor]                                                                                                 |
| RFACV     | Set resolution factor vertical (to add a margin)                        | RFACV [factor]                                                                                                 |
| RMETHH    | Set resolution method to be used horizontally                           | RMETHH [method]                                                                                                |
| RMETHV    | Set resolution method to be used vertically                             | RMETHV [method]                                                                                                |
| RSZONEDH  | Set half of vertical dimension of resolution zone in ft                 | RSZONEDH [height]                                                                                              |
| RSZONER   | Set horizontal radius of resolution zone in nm                          | RSZONER [radius]                                                                                               |
| RUNWAYS   | List available runways on an airport                                    | RUNWAYS ICAO                                                                                                   |
| [[SAVEIC|Simulation control#saveic-save-initial-condition]]    | Save current situation as IC                                            | SAVEIC filename                                                                                                |
| [[SCEN|Simulation control#scen-scenario-name]]      | Give current situation a scenario name                                  | SCEN scenname                                                                                                  |
| SEED      | Set seed for all functions using a randomizer (e.g.mcre,noise)          | SEED value                                                                                                     |
| SKYLOG    | SKYLOG data logging on                                                  | SKYLOG ON/OFF,[dt] or LISTVARS or SELECTVARS var1,...,varn                                                     |
| SNAPLOG   | SNAPLOG data logging on                                                 | SNAPLOG ON/OFF,[dt] or LISTVARS or SELECTVARS var1,...,varn                                                    |
| SPD       | Speed command (autopilot)                                               | SPD acid,spd (CAS-kts/Mach)                                                                                    |
| SSD       | Show state-space diagram (=conflict prevention display/predictive ASAS) | SSD acid/ALL/OFF                                                                                               |
| SWRAD     | Switch on/off elements and background of map/radar view                 | SWRAD GEO/GRID/APT/VOR/WPT/LABEL/ADSBCOVERAGE/TRAIL [dt]/[value]                                               |
| SYMBOL    | Toggle aircraft symbol                                                  | SYMBOL                                                                                                         |
| SYN       | Macro for generating synthetic (geometric) traffic scenarios            | SYN: Possible subcommands: HELP, SIMPLE, SIMPLED, DIFG, SUPER,MATRIX, FLOOR, TAKEOVER, WALL, ROW, COLUMN, DISP |
| TAXI      | Switch on/off ground/low altitude mode, prevents auto-delete at 1500 ft | TAXI ON/OFF : OFF auto deletes traffic below 1500 ft                                                           |
| [[TIME|Simulation control#time-set-clock-time]]      | Set simulated clock time                                                | TIME RUN(default) / HH:MM:SS.hh / REAL / UTC                                                                   |
| TRAIL     | Toggle aircraft trails on/off                                           | TRAIL ON/OFF, [dt] OR TRAIL acid color                                                                         |
| VNAV      | Switch on/off VNAV mode, the vertical FMS mode (autopilot)              | VNAV acid,[ON/OFF]                                                                                             |
| VS        | Vertical speed command (autopilot)                                      | VS acid,vspd (ft/min)                                                                                          |
| WIND      | Define a wind vector as part of the 2D or 3D wind field                 | WIND lat,lon,alt/*,dir,spd,[alt,dir,spd,alt,...]                                                               |
| ZONEDH    | Set half of the vertical protected zone dimensions in ft                | ZONEDH [height]                                                                                                |
| ZONER     | Set the radius of the horizontal protected zone dimensions in nm        | ZONER [radius]                                                                                                 |
| ZOOM      | Zoom display in/out, you can also use +++ or -----                      | ZOOM IN/OUT or factor                                                                                          |

## Command synonyms
To maintain full compatibility with the TMX simulator, several commands can also be called by their synonym. The following table lists the currently available synonyms.

Synonym | Original function | Description
--------|-------------------|------------
? | HELP | Show help on a command, show pdf or write list of commands to file
CLOSE | QUIT | Quit program/Stop simulation
CONTINUE | OP | Start/Run simulation or continue after pause
CREATE | CRE | Create an aircraft
DELETE | DEL | Delete command (aircraft, wind, area)
DELWP | DELWPT | Delete a waypoint from a route (FMS)
DELROUTE | DELRTE | Delete for this a/c the complete route/dest/orig (FMS)
DIRECTTO | DIRECT | Go direct to specified waypoint in route (FMS)
DIRTO | DIRECT | Go direct to specified waypoint in route (FMS)
DISP | SWRAD | Switch on/off elements and background of map/radar view
END | QUIT | Quit program/Stop simulation
EXIT | QUIT | Quit program/Stop simulation
FWD | FF | Fast forward the simulation
HEADING | HDG | Heading command (autopilot)
HMETH | RMETHH | Set resolution method to be used horizontally
HRESOM | RMETHH | Set resolution method to be used horizontally
HRESOMETH | RMETHH | Set resolution method to be used horizontally
LOAD | IC | Initial condition: (re)start simulation and open scenario file
OPEN | IC | Initial condition: (re)start simulation and open scenario file
PAUSE | HOLD | Pause(hold) simulation
Q | QUIT | Quit program/Stop simulation
RESOFACH | RFACH | Set resolution factor horizontal (to add a margin)
RESOFACV | RFACV | Set resolution factor vertical (to add a margin)
RUN | OP | Start/Run simulation or continue after pause
SAVE | SAVEIC | Save current situation as IC
SPEED | SPD | Speed command (autopilot)
START | OP | Start/Run simulation or continue after pause
STOP | QUIT | Quit program/Stop simulation
TURN | HDG | Heading command (autopilot)
VMETH | RMETHV | Set resolution method to be used vertically
VRESOM | RMETHV | Set resolution method to be used vertically
VRESOMETH | RMETHV | Set resolution method to be used vertically