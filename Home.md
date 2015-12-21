# Installation

## Get Python
BlueSky is built upon Python 2.x. You need to have a operation Python environment to run this simulator. To install Python properly on your computer (Windows, Linux, Mac OS) please refer to the following guide:

http://docs.python-guide.org/en/latest/starting/installation/

_**Not a geek?**_  
If you are not experienced command line user, you can checkout the following package solution:
* Python(x,y): https://python-xy.github.io/
* Anaconda: https://www.continuum.io/downloads
* or, refer to this python website: https://www.python.org/download/alternatives/

## Get extra python libraries
* scipy
* numpy
* matplotlib
* PyQt5 (recommended) or PyQt4 [built with Python 2, NOT Python 3]
* pygame (for the older version of rendering)

## Get BlueSky
1. Simple checkout the code from master branch of this repository:  
`git clone https://github.com/ProfHoekstra/bluesky.git`

2. run checkup script: `python check.py`. Install missing package if there is any. 

3. Run main program: `python BlueSky.py`

4. First time the main program will create an setting file `settings.cfg`, and generating data files for graphic rendering. This make take a couple of minutes.