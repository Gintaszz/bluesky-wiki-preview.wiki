The [geo.py](https://github.com/TUDelft-CNS-ATM/bluesky/blob/master/bluesky/tools/geo.py) module is a BlueSky tool that defines a set of standard geographic functions and constants for coding in BlueSky. 

Some standard geographic functions available include:

1. Calculating the earth's radius \[m\] with the World Geodetic System [WGS'84](https://en.wikipedia.org/wiki/World_Geodetic_System) geoid definition. The input used in this function is the latitude \[deg\].

### Usage:
```python 
...
IN: lat1 = 53 
# call function
Radius = rwgs84(lat1)
Print(Radius)
OUT: 6364538.974408425
...
```




