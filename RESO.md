# RESO: Conflict resolution method
Select the conflict resolution (CR) method. Without arguments, the current method and the available methods are shown.

Only **MVP** is built in. Other methods are provided by plugins and appear in the list after loading the plugin with [[PLUGINS]]:

|Method|How to make it available|Description
|---|---|---
|OFF|built in|No conflict resolution
|MVP|built in|[Modified Voltage Potential](http://sesarinnovationdays.eu/files/2016/Papers/SIDs_2016_paper_22.pdf)
|EBY|`PLUGINS LOAD EBY`|[Method developed by Martin S. Eby](https://www.ll.mit.edu/publications/journal/pdf/vol07_no2/7.2.6.selforganizing.pdf)
|SWARM|`PLUGINS LOAD SWARM`|[Swarm theory](http://www.sciencedirect.com/science/article/pii/S1877050912006965)
|SSD|`PLUGINS LOAD SSD`|Solution-space diagram based resolution (needs the `pyclipper` package)

Conflict resolution only acts on conflicts that are detected, so conflict detection must be on as well (see [[CDMETHOD]] or `ASAS ON`). Selecting a resolution method also selects the default resume-navigation method (see [[RESNAV]]).

**Usage:**

    RESO [method]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
method|txt|No|OFF, MVP, or a method provided by a plugin

**Example:**

    ASAS ON
    RESO MVP

[[Back to command reference.|Command Reference]]
