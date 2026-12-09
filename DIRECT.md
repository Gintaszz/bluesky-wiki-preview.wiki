# DIRECT: Fly direct to a waypoint
Go direct to the specified waypoint in route (FMS)

Synonyms: DCT, DIRECTTO, DIRTO

**Usage:**

    DIRECT acid wpname

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
acid|txt|Yes|Aircraft id
wpname|txt|Yes|Waypoint name [1]

[1] The waypoint name needs to start with an alphanumerical character

**Example:**

    ADDWPT KL001 SPY
    ADDWPT KL001 PAM
    DIRECT KL001 PAM

[[Back to command reference.|Command Reference]]
