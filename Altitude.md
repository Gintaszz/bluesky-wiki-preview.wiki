# Entering Altitude

Altitudes can be entered in two formats:

### Expressed in feet
The default unit is feet. Don't add "ft" to the number: `5000` works, `5000ft` gives an error.

### Flight level
A flight level starts with "FL", e.g. `FL250` equals 25000 ft. The flight level must be an integer of at least two digits: `FL5` gives an error, use `FL05` or `FL050`.

**Example:**

    ALT KL001 5000
    ALT KL001 FL250
    ALT KL001 FL050

[[Back to command reference.|Command Reference]]
