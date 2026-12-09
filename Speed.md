# Entering Speed

Speeds can be entered as calibrated airspeed (CAS) or as a Mach number:

### Calibrated Airspeed
By default, speed values are calibrated airspeed in knots, e.g. `250`.

### Mach number
A value is taken as a Mach number when it is below the CAS/Mach threshold. This threshold is 2 by default, so `0.78`, `.78` and `1.5` are all Mach numbers. You can also put the letter M in front: `M0.78` or `M.78`. The threshold can be changed with [[CASMACHTHR]].

**Example:**

    SPD KL001 250
    SPD KL001 0.78
    SPD KL001 M.78

[[Back to command reference.|Command Reference]]
