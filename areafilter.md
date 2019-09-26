# Area Filter 

The Area Filter module (areafilter.py) is part of the set of BlueSky tools. This module is used to define an [AREA](https://github.com/TUDelft-CNS-ATM/bluesky/wiki/AREA) or to [DELETE ](https://github.com/TUDelft-CNS-ATM/bluesky/wiki/DEL) an area of a shape; for example [BOX](https://github.com/TUDelft-CNS-ATM/bluesky/wiki/BOX), [CIRCLE](https://github.com/TUDelft-CNS-ATM/bluesky/wiki/CIRCLE), [POLY](https://github.com/TUDelft-CNS-ATM/bluesky/wiki/POLY) and [POLYALT](https://github.com/TUDelft-CNS-ATM/bluesky/wiki/POLYALT). 

We will use the Box shape as an example for defining an area in areafilter.py:

```python 
...
def defineArea(areaname, areatype, coordinates, top=1e9, bottom=-1e9):
    """Define a new area"""
    if areatype == 'BOX':
        areas[areaname] = Box(areaname, coordinates, top, bottom)
    # Pass the shape on to the screen object
    bs.scr.objappend(areatype, areaname, coordinates)
...
```
Once the area is defined in areafilter.py, classes can be initialised in order to draw and thus visualise the box shape:

```python 
...
class Shape:
    def __init__(self, shape, name, coordinates, top=1e9, bottom=-1e9):
        self.raw = dict(name=name, shape=shape, coordinates=coordinates)
        self.coordinates = coordinates
        self.top = np.maximum(bottom, top)
        self.bottom = np.minimum(bottom, top)
...
class Box(Shape):
    def __init__(self, name, coordinates, top=1e9, bottom=-1e9):
        super(Box, self).__init__('BOX', name, coordinates, top, bottom)
        # Sort the order of the corner points
        self.lat0 = min(coordinates[0], coordinates[2])
        self.lon0 = min(coordinates[1], coordinates[3])
        self.lat1 = max(coordinates[0], coordinates[2])
        self.lon1 = max(coordinates[1], coordinates[3])
...
``` 
Now that the shape has been defined, we can call the Register. 

```python 
...
from bluesky.tools.areafilter import areafilter 
...
```
As shown in this example, different shapes can be incorporated to the areafilter.py. 

