Let's look at the commands that you can use to control your simulations. 

We will cover the commands that allow you to pause, start, reset, fast forward and stop your simulations. Furthermore, we will look at how to set the simulated (clock) time and simulation time step. 

First run the BlueSky. Notice the values of the parameters in the Simulation State panel.

![Simulation_state](bluesky_simulation_state.png)

In this tutorial we will discuss the following parameters:
 
* **t** - simulation time
* **delta t** - simulation time step
* **Speed** - multiplication factor for fast-time simulations
* **UTC** - simulated clock time
* **Mode** - simulation mode

The simulation time **t** as well as the clock time **UTC** are at 00:00:00, which is logical since we have not created any aircraft yet and there is nothing to simulate. You can also see that the simulation is in the _Init_ **Mode** or in other words is in its initial state.  

To start your simulation, let's create an aircraft with the call sign KL001 by typing the following command in the command line

    CRE KL001 B737 52 3 180 FL100 300

You can find more about the aircraft creation command at [[Creating a single aircraft]].

You should see a newly created aircraft as shown in the figure below.

![Create_aircraft](bluesky_create_aircraft_output.png)

Notice how the simulation time **t** and the clock time **UTC** started increasing. This indicates that your simulation is running. Additionally, you can see that **Mode** has changed to _Operate_. 


Now let's explore the commands you can use to control your simulation.  

First let your simulation run for 10 seconds. Then type HOLD in the command line. Notice how the simulation time **t** and the clock time **UTC** have stopped and the simulation **Mode** has changed to _Hold_. You have paused your simulation :smiley:

Alternatively, you can pause your simulation by pressing the Hold button in the Simulation Controls panel.

![Simulation_controls](bluesky_simulation_controls.png)

After some time your simulation has being paused, you probably would like to continue it. Type OP in the command line or press button **Op** in the Simulation Controls panel. Notice how the simulation time **t** and the clock time **UTC** started increasing and the simulation **Mode** has changed to _Operate_.

While it is a lot of fun to observe your simulation running in the real time :grinning:, you might get a bit tired while waiting for your 2 hour simulation to finally get finished :sleeping:. Luckily you can fast-forward your simulation. 

Similar to the previously discussed commands, you can fast-forward your simulation by typing FF in the command line or by pressing the **Fast** button in the Simulation Controls panel. 

Keep in mind that you can fast-forward only a running simulation. Therefore, if your simulation is paused and you would like to fast-forward it, first restart it with Op command/button and then fast-forward it.   

You can verify that you fast-forward your simulation by checking the **Speed** parameter in the Simulation State panel and by noticing how fast your aircraft left the visible part of the map :airplane:.   

![FastForward](fast_forward.png)

    FF [timeinsec]

fast forwards the simulation. You can observe it on the Simulation State panel ([[The BlueSky Interface]]). If the command is given an argument

    FF 10 

the simulation is fast forwarded by 10 seconds. When command is given without an argument

    FF

the simulation is fast forwarded by the maximum time interval possible for the simulation.  

# Stop Simulation

    QUIT

stops the simulation and closes the BlueSky window. 

# Reset Simulation

    RESET 

resets the simulation.

# Set Clock Time

    TIME RUN(default)/HH:MM:SS.hh/REAL/UTC 

sets the clock time, denoted **UTC** on the Simulation State panel ([[The BlueSky Interface]]). 

    TIME RUN 

sets the clock time equal to the simulation time, denoted **t** on the Simulation State panel ([[The BlueSky Interface]]).

    TIME 22:22:22 

sets the clock time equal to 22 hours, 22 minutes, and 22 seconds.

    TIME REAL 

sets the clock time equal to the time on your computer.

    TIME UTC 

sets the clock time equal to the UTC time. 

Next tutorial: [[Scenario Files]]