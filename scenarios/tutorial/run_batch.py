"""Run the areas-logging scenario three times from Python, without GUI.

Run from your BlueSky folder (the one that contains 'scenario' and 'output'):
    python run_batch.py
"""
import bluesky as bs

# Start BlueSky as a single simulation, without networking and without GUI
bs.init(mode='sim', detached=True)

# Name of each run, and the commands that make it different
runs = {
    'noreso':    [],
    'mvp':       ['RESO MVP'],
    'mvp-zone7': ['RESO MVP', 'ZONER 7'],
}

for name, commands in runs.items():
    bs.stack.stack('IC areas-logging.scn')
    bs.stack.stack(f'SCEN {name}')       # used in the names of the log files
    bs.sim.step()                        # loads the scenario
    bs.sim.step()                        # runs the scenario's commands at 00:00:00

    # Our own commands come after those of the scenario. This matters:
    # ASAS ON in the scenario would reset a ZONER that was given before it.
    for cmd in commands:
        bs.stack.stack(cmd)

    # Step the simulation as fast as possible until the scenario says HOLD
    while bs.sim.state != bs.HOLD:
        bs.sim.step()
    print(f'{name}: finished at t = {bs.sim.simt:.0f} s')

# Resetting the simulation closes the log files of the last run
bs.sim.reset()
