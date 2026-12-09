# PLOT: Plot a variable
Plot a simulation variable over time (or against another variable) in the GUI. The graph opens in the **Graphs** tab of the info window.

**Usage:**

    PLOT [x], y, [dt], [colour], [figure]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
x|txt|No|Variable on the x-axis (default: simulation time)
y|txt|Yes|Variable on the y-axis
dt|float|No|Update interval in seconds
colour|txt|No|Line colour
figure|int|No|Figure number

**Example:**

    PLOT traf.alt[0]
    LEGEND altitude

See also: [[LEGEND]], [[INFO]].

[[Back to command reference.|Command Reference]]
