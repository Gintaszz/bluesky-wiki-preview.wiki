"""Compare the runs of the 'Batch and headless runs' tutorial.

Run from your BlueSky folder (the one that contains 'output'):
    python compare_runs.py
"""
from itertools import combinations
from pathlib import Path
import numpy as np
import pandas as pd

RUNS = ['noreso', 'mvp', 'mvp-zone7']


def newest(pattern):
    """Return the most recent log file in the output folder that matches pattern."""
    files = list(Path('output').glob(pattern))
    if not files:
        raise SystemExit(f'No file output/{pattern} found. Did the run finish?')
    return max(files, key=lambda f: f.stat().st_mtime)


def closest_approach(traf):
    """Smallest horizontal distance [NM] between two aircraft that are
    less than 1000 ft apart vertically, over all logged time steps."""
    dmin = np.inf
    for _, t in traf.groupby('simt'):
        for (_, a), (_, b) in combinations(t.iterrows(), 2):
            if abs(a['alt'] - b['alt']) < 1000 * 0.3048:
                dy = (a['lat'] - b['lat']) * 60.0
                dx = (a['lon'] - b['lon']) * 60.0 * np.cos(np.radians(a['lat']))
                dmin = min(dmin, np.hypot(dx, dy))
    return dmin


rows = []
for run in RUNS:
    conf = pd.read_csv(newest(f'CONFLOG_{run}_*.log'), comment='#', header=None)
    flst = pd.read_csv(newest(f'FLSTLOG_{run}_*.log'), comment='#', header=None)
    traf = pd.read_csv(newest(f'TRAFLOG_{run}_*.log'), comment='#',
                       names=['simt', 'id', 'lat', 'lon', 'alt', 'cas'])
    rows.append(dict(run=run,
                     conflicts=conf[1].iloc[-1],
                     closest_nm=closest_approach(traf),
                     distance_nm=flst[4].sum(),
                     work_MJ=flst[6].sum()))

print(pd.DataFrame(rows).round(1).to_string(index=False))
