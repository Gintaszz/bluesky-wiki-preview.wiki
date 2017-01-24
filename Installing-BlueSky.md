# Installing BlueSky
BlueSky is developed in Python 2.x, and as such runs on a variety of platforms. Instructions for installing the BlueSky source and its dependencies are given below for Windows, MacOS and Linux. If you just want to try BlueSky without having to worry about source code and dependencies you can also use the [BlueSky package releases](https://github.com/ProfHoekstra/bluesky/releases), which are available for Windows and MacOS.

## Installation instructions for MacOS
### Option 1: Anaconda
The easiest way to start using the BlueSky source code on MacOS is to install a Python distribution such as [Anaconda for MacOS](https://www.continuum.io/downloads#osx). There are two versions available, Python 3.x and Python 2.x. BlueSky requires the latter. The default destination for Anaconda is in your home directory, which also works fine for BlueSky.

In addition to the basic installation of Anaconda, BlueSky also requires you to install a couple of additional libraries. You can use the _conda_ command-line tool for this. In a terminal, execute the following commands:

     conda install pyopengl-accelerate

If you think your computer might not be able to run the openGL version of BlueSky you should also install pygame:

    pip install pygame

After this you're all set. Download the BlueSky source from GitHub by cloning, forking, or just downloading the zip file [here](https://github.com/ProfHoekstra/bluesky/archive/master.zip).

### Option 2: MacPorts
If you prefer you can also install the required dependencies using MacPorts. Assuming you already have MacPorts installed, use _port_ to install the following additional dependencies:

    sudo port install py27-pyqt5 py27-opengl-accelerate py27-game