# Installing BlueSky

BlueSky is developed in Python 3, and as such runs on a variety of platforms. If you just want to try BlueSky without having to worry about source code and dependencies you can also use the [BlueSky package releases](https://github.com/ProfHoekstra/bluesky/releases), which are available for Windows and MacOS.

## Dependencies
If you do not have a running Python 3 enviroment, please skip to "Install Python 3" section. If you have a running Python 3 enviroment, following Python libraries are required:

- scipy
- pandas
- matplotlib
- msgpack
- pyzmq
- pyqt>=4.7
- PyOpenGL>=3.1.1
- pygame.

## Install BlueSky

Download the BlueSky source from GitHub by cloning, forking, or just downloading the zip file [here](https://github.com/ProfHoekstra/bluesky/archive/master.zip). Instructions to run BlueSky are described in the next [[chapter|Running BlueSky]].

## Install Python 3

There are three installation options for python (two for windows)
* Manual installation of python from [Python.org](https://www.python.org/downloads/)
* Installation of a python application bundle such as Anaconda
* Installation using the native package manager of the OS (recommended for Linux, not available for Windows)

### Windows

Install Python from [Python.org](https://www.python.org/downloads/). In the Windows installer the PATH to be added.  Python will also install the python package manager pip. To install the modules use the `pip install 'modulename'` in a Console with sufficient rights (**administrator**). Then open a Console (or in Windows Run a Command Prompt as Adminstrator) and run the followwing commands:

    pip install pyqt pyqtwebengine numpy scipy matplotlib pyopengl pyopengl-accelerate msgpack zmq pygame pandas

In Microsoft Windows you can also right-click and select "Run as Administrator" for the supplied file: 

    install-required-modules-windows-run-as-administrator.bat


### Mac OS 
It is not recommended to use the default Python distribution that comes with the Mac OS for BlueSky.
 
If you prefer you can also install the required dependencies using MacPorts. Assuming you already have MacPorts installed, use _port_ to install the following additional dependencies:

    sudo port install python37
    sudo port select --set python python37
    sudo port install py37-scipy
    sudo port install py37-pyqt5 +webengine
    sudo port install py37-matplotlib +qt5
    sudo port install py37-opengl py37-opengl-accelerate
    sudo port install py37-game
    sudo port install py37-zmq py37-msgpack py37-pandas

You can aslo use the Anaconda or Miniconda Python distribution. Please see later section.


### Linux
Each Linux distribution has its own package management software. You can use it to install the required dependencies for BlueSky.


### Anaconda or Miniconda
Another way to start using the BlueSky source code is to install a Python distribution such as [Anaconda](https://www.continuum.io/downloads). The anaconda bundle is provided both as a python2 and a python3 version. BlueSky runs only in Python 3. For the Windows and Linux versions of Anaconda you also have to choose between 64-bits and 32-bits, 64-bits is recommended. Anaconda also provides a stripped-down version of their distribution (Miniconda), which only installs python and the conda installation tool. You can also use miniconda, but this requires manual installation of more dependencies. As such, using the full distribution of Anaconda is recommended. The default destination for Anaconda is in your home directory, which also works fine for BlueSky.

In addition to the basic installation of Anaconda, BlueSky also requires you to install a couple of additional libraries. You can use the _conda_ command-line tool for this. However for pyopengl the current version in conda does not work, so for these use pip install. In a terminal (in Windows: Anaconda prompt or PowerShell), execute the following commands:

     pip install pyopengl pyopengl-accelerate pygame

If you have the Miniconda you need more packages:

    conda install pyqt numpy scipy matplotlib pandas
    pip install msgpack pyzmq pygame


## Troubleshoot

On Linux, using Anaconda has some issues. If you still prefer Anaconda over the native package manager of your Linux distribution, you can use these fixes:

Running BlueSky on Linux using Anaconda can give you an error saying that the 'xcb' plugin for OpenGl could not be found. You can fix this by adding the following to your console profile file (either `~/.bashrc`, `~/.profile`, or `~/.bash_profile`):

    export QT_PLUGIN_PATH=/usr/lib/x86_64-linux-gnu/qt5/plugins/platforms/

Possibly, your conda files also need updating, which can be performed by following [these](http://docs.glueviz.org/en/stable/known_issues.html#d-viewers-not-working-on-linux-with-pyqt5) instructions.




