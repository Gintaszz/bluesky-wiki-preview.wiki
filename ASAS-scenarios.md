# Conflict detection and resolution
In this tutorial you will let two aircraft fly into each other, make BlueSky detect the conflict, and then let it resolve the conflict automatically. At the end you'll run a "super conflict" with eight aircraft and log the results.

BlueSky's **Airborne Separation Assurance System (ASAS)** consists of two parts:

* **Conflict detection (CD)** predicts whether two aircraft will come closer than the separation minimum (their *protected zone*) within a certain *lookahead time*. When that happens, the two aircraft are *in conflict*. If they actually get closer than the minimum, it is a *loss of separation* (LoS).
* **Conflict resolution (CR)** changes the heading, speed and/or vertical speed of aircraft in conflict so that the loss of separation is avoided.

The defaults are a protected zone of 5 NM horizontally and 1000 ft vertically, and a lookahead time of 300 seconds.

## Before you start
Download the two scenario files used in this tutorial and save them in your BlueSky `scenario` folder:

* [cdr-headon.scn](scenarios/tutorial/cdr-headon.scn)
* [cdr-supercircle.scn](scenarios/tutorial/cdr-supercircle.scn)

If you installed BlueSky with pip, the scenario folder is `bluesky/scenario` in your home folder. In a source installation it is the `scenario` folder of the repository.

## Step 1: A head-on conflict
Load the first scenario:

    IC cdr-headon.scn

Two A320s, AC1 and AC2, are now flying towards each other at FL200, about 40 NM apart. The scenario switched on trails ([[TRAIL]]) and protected zones ([[SHOWPZ]]), so you see a circle with a 5 NM radius around each aircraft. It also switched on conflict detection with `ASAS ON`, and switched resolution off with `RESO OFF`.

![Head-on conflict detected](images/cdr_headon_conflict.png)

Look at the status bar under the map: it shows **Conflicts: 1/1**. The first number is the number of current conflicts, the second the total so far. The aircraft are drawn in a different colour because they are in conflict.

Let the simulation run (you can speed it up with [[FF]] or the FF button). After about 3 minutes of simulated time the protected zones overlap and the aircraft fly straight through each other. The status bar now also counts **LoS: 1/1**.

## Step 2: Switch on conflict resolution
Reload the scenario and switch on resolution with the Modified Voltage Potential (MVP) method:

    IC cdr-headon.scn
    RESO MVP

Run the simulation again. As soon as the conflict is detected, both aircraft turn away from each other, pass at more than 5 NM, and then turn back to their original heading. There is no loss of separation this time.

![Head-on conflict resolved with MVP](images/cdr_headon_resolved.png)

In our test run the aircraft stayed 6.3 NM apart: MVP resolves to the protected zone plus a small margin.

> **Tip:** `RESO` without arguments shows the current method and the available methods. Only OFF and MVP are built in; the EBY, SWARM and SSD methods are plugins that you first load with `PLUGINS LOAD EBY` (or SWARM, SSD). See [[RESO]].

When does an aircraft return to its own route? That is decided by the *resume navigation* method, see [[RESNAV]]. By default an aircraft resumes its own navigation once both aircraft have passed their closest point of approach (PASTCPA).

## Step 3: A super conflict
Now load the second scenario:

    IC cdr-supercircle.scn

Eight aircraft are placed on a circle with a radius of 24 NM and all fly towards the centre at the same altitude. Every aircraft is in conflict with every other aircraft: 8 × 7 / 2 = 28 conflict pairs. This scenario already has `RESO MVP` switched on. Run it and watch how the aircraft spread out.

![Super conflict with eight aircraft](images/cdr_supercircle.png)

The scenario stops after 10 minutes. With MVP there are **28 conflicts and no loss of separation**. Now try the same scenario without resolution:

    IC cdr-supercircle.scn
    RESO OFF

Without resolution, all 28 pairs lose separation.

## Step 4: Experiment with the settings
The settings below change how conflicts are detected and resolved. Loading a scenario resets the simulation, including all these settings, to the defaults. So for each experiment, first reload the scenario with `IC cdr-supercircle.scn`, *then* type the command, and let it run. Compare the number of LoS in the status bar. These are the results we got:

|Command|What it changes|Result in our run
|---|---|---
|*(default)*|MVP, heading and speed|0 LoS, minimum distance 5.0 NM
|`RMETHH HDG`|Resolve with heading changes only|0 LoS
|`RMETHH SPD`|Resolve with speed changes only|22 LoS: speed changes alone are not enough
|`DTLOOK 60`|Look only 60 s ahead instead of 300 s|6 LoS: conflicts are detected too late
|`ZONER 8`|Protected zone of 8 NM instead of 5 NM|0 LoS, minimum distance 8.0 NM
|`RFACH 0.5`|Only make half of the required manoeuvre|28 LoS

If you want a setting to be part of the scenario, add it to the scenario file instead, e.g. `00:00:00.00>ZONER 8`.

See [[CDMETHOD]], [[RESO]], [[RMETHH]], [[RMETHV]], [[DTLOOK]], [[ZONER]], [[ZONEDH]], [[RFACH]], [[NORESO]] and [[RESOOFF]] for all options.

## Step 5: Log the conflicts
For an experiment you want numbers in a file rather than on the screen. The super-circle scenario already does this. Open it in a text editor and look at the last lines:

    00:00:00.00>BOX EXPAREA 51.8 1.8 53.2 4.2
    00:00:00.00>EXP EXPAREA
    00:00:00.00>CONFLOG ON

[[BOX]] defines an area, [[EXP]] makes it the *experiment area*, and [[CONFLOG]] logs the number of conflicts inside that area. After running the scenario you will find a file `CONFLOG_cdr-supercircle_<date>_<time>.log` in the BlueSky `output` folder:

    # simt
    1.00000000,28
    7.00000000,30
    9.00000000,32
    ...

Each line has the simulation time and the cumulative number of conflicts. It counts more than 28 because a pair can get into conflict again after it was resolved, when the aircraft turn back towards the centre. To log other variables, create your own logger with [[CRELOG]], see [[Data Logging]].

## What's next?
* Run many variations of a scenario automatically: [[Batch and headless runs]].
* Write your own conflict detection or resolution method in a plugin: see [[ASAS|asas]] and [[Creating a BlueSky plugin|plugin]].

Next tutorial: [[Full flight path scenarios]]
