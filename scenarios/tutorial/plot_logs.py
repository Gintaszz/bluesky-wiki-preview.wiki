"""Plot the log files of the 'Areas and data logging' tutorial.

Run from your BlueSky folder (the one that contains 'output'):
    python plot_logs.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def newest(pattern):
    """Return the most recent log file in the output folder that matches pattern."""
    return max(Path('output').glob(pattern), key=lambda f: f.stat().st_mtime)


# --- Our own periodic logger -------------------------------------------------
# Lines starting with '#' are the header, so skip them and name the columns ourselves
traf = pd.read_csv(newest('TRAFLOG_areas-logging_*.log'), comment='#',
                   names=['simt', 'id', 'lat', 'lon', 'alt', 'cas'])
traf['alt_ft'] = traf['alt'] / 0.3048     # BlueSky logs in SI units: metres
traf['cas_kts'] = traf['cas'] / 0.514444  # and metres per second

# --- The flight statistics logger -------------------------------------------
try:
    flst = pd.read_csv(newest('FLSTLOG_areas-logging_*.log'), comment='#', header=None)
    flst = flst.iloc[:, [0, 1, 3, 4, 6]]
    flst.columns = ['t_exit', 'id', 'time_in_area', 'dist_nm', 'work_MJ']
    print(flst.to_string(index=False))
except pd.errors.EmptyDataError:
    print('The newest FLSTLOG file is empty. Type RESET in BlueSky (or close it) '
          'to finish writing the log files, and make sure the scenario ran until '
          'it stopped by itself.')

# --- Plots ---------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
for acid, track in traf.groupby('id'):
    ax1.plot(track['lon'], track['lat'], label=acid)
    ax2.plot(track['simt'] / 60, track['alt_ft'], label=acid)
ax1.set_xlabel('Longitude [deg]')
ax1.set_ylabel('Latitude [deg]')
ax1.set_title('Ground tracks')
ax1.set_aspect(1.6)
ax2.set_xlabel('Simulation time [min]')
ax2.set_ylabel('Altitude [ft]')
ax2.set_title('Altitude')
ax2.legend()
fig.tight_layout()
plt.show()
