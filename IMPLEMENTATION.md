# IMPLEMENTATION: Select an alternative implementation
Replace a core BlueSky class by an alternative implementation, usually one added by a plugin. Without arguments, the list of replaceable classes is shown; with only a base class, its available implementations are shown.

Synonyms: IMPL, IMPLEMENT

**Usage:**

    IMPLEMENTATION [base, implementation]

**Arguments:**

|Name|Type|Required|Description
|--------|------|---|---------------------------------------------------
base|txt|No|Replaceable base class, e.g. CONFLICTDETECTION, PERFBASE, WINDSIM
implementation|txt|No|Name of the implementation to select

**Example:**

    IMPLEMENTATION
    IMPLEMENTATION PERFBASE

[[Back to command reference.|Command Reference]]
