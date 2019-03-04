# Installing BlueSky
BlueSky is developed in Python 3, and as such runs on a variety of platforms. Instructions for installing the BlueSky source and its dependencies are given below for Windows, MacOS and Linux. If you just want to try BlueSky without having to worry about source code and dependencies you can also use the [BlueSky package releases](https://github.com/ProfHoekstra/bluesky/releases), which are available for Windows and MacOS.

There are three installation options for python (two for windows)
* Manual installation of python from [Python.org](https://www.python.org/downloads/)
* Installation of a python application bundle such as Anaconda
* Installation using the native package manager of the OS (recommended for Linux, not available for Windows)

Each of the options is briefly described below:

## Manual installation of Python 3 and modules
Install Python from [Python.org](https://www.python.org/downloads/). In the Windows installer the PATH to be added.  Python will also install the python package manager pip. To install the modules use the `pip install 'modulename'` in a Console with sufficient rights (administrator). Then open a Console (or in Windows Run a Command Prompt as Adminstrator) and run the followwing commands:

    pip install pyqt pyqtwebengine numpy scipy matplotlib pyopengl pyopengl-accelerate msgpack zmq pygame pandas

In Microsoft Windows you can also right-click and select "Run as Administrator" for the supplied file: 

    install-required-modules-windows-run-as-administrator.bat

## Python installation using distribution bundle Anaconda
Another way to start using the BlueSky source code is to install a Python distribution such as [Anaconda](https://www.continuum.io/downloads). The anaconda bundle is provided both as a python2 and a python3 version. BlueSky runs only in Python 3. For the Windows and Linux versions of Anaconda you also have to choose between 64-bits and 32-bits, 64-bits is recommended. Anaconda also provides a stripped-down version of their distribution (Miniconda), which only installs python and the conda installation tool. You can also use miniconda, but this requires manual installation of more dependencies. As such, using the full distribution of Anaconda is recommended. The default destination for Anaconda is in your home directory, which also works fine for BlueSky.

In addition to the basic installation of Anaconda, BlueSky also requires you to install a couple of additional libraries. You can use the _conda_ command-line tool for this. However for pyopengl the current version in conda does not work, so for these use pip install. In a terminal (in Windows: Anaconda prompt or PowerShell), execute the following commands:

     pip install pyopengl pyopengl-accelerate

If you have the stripped-down version of Anaconda you need more packages:

    conda install pyqt numpy scipy matplotlib msgpack pyzmq pandas

Conda does not know the pygame library. The pygame versions use a single process version of the GUI with less requirements in your hardware. For example if you think your computer might not be able to run the latest OpenGL version of BlueSky,  then you need pygame graphics library (based on SDL):

    pip install pygame

On Linux, using Anaconda has some issues. If you still prefer Anaconda over the native package manager of your Linux distribution, you can use these fixes:

Running BlueSky on Linux using Anaconda can give you an error saying that the 'xcb' plugin for OpenGl could not be found. You can fix this by adding the following to your console profile file (either `~/.bashrc`, `~/.profile`, or `~/.bash_profile`):

    export QT_PLUGIN_PATH=/usr/lib/x86_64-linux-gnu/qt5/plugins/platforms/

Possibly, your conda files also need updating, which can be performed by following [these](http://docs.glueviz.org/en/stable/known_issues.html#d-viewers-not-working-on-linux-with-pyqt5) instructions.


## Python installation using the native package manager
Both Linux and MacOS have their own extensive package management systems. Especially for Linux, this is the preferred way of installing python, since this way all dependencies are guaranteed to be correct for your distribution.

### MacOS: MacPorts
If you prefer you can also install the required dependencies using MacPorts. Assuming you already have MacPorts installed, use _port_ to install the following additional dependencies:

    sudo port install python37
    sudo port select --set python python37
    sudo port install py37-scipy
    sudo port install py37-pyqt5 +webengine
    sudo port install py37-matplotlib +qt5
    sudo port install py37-opengl py37-opengl-accelerate
    sudo port install py37-game
    sudo port install py37-zmq py37-msgpack py37-pandas

### Linux: Your distribution's package manager
Each Linux distribution has its own package management software. You can use it to install the required dependencies for BlueSky. Typically python is already available by default on a Linux system. In addition, BlueSky relies on pyqt>=4.7, PyOpenGL>=3.1.1, numpy, scipy, matplotlib, and optionally pygame.

## Installation of BlueSky itself
After this you're all set. Download the BlueSky source from GitHub by cloning, forking, or just downloading the zip file [here](https://github.com/ProfHoekstra/bluesky/archive/master.zip). Instructions to run BlueSky are described in the next [[chapter|Running BlueSky]].