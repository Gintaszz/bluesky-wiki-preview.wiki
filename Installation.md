# Installing BlueSky
BlueSky is developed in Python 3, and as such runs on a variety of platforms. Instructions for installing the BlueSky source and its dependencies are given below for Windows, MacOS and Linux. If you just want to try BlueSky without having to worry about source code and dependencies you can also use the [BlueSky package releases](https://github.com/ProfHoekstra/bluesky/releases), which are available for Windows and MacOS.

## Manual install of Python 3 and modules
Install Python from [Python.org](https://www.python.org/downloads/). In the Windows installer the PATH to be added.  Python will also install pip. To install the modules use the "pip install _modulename_" in a Console with sufficent right (administrator or su). Then open a Console (or in Windows Run a Command Prompt as Adminstrator) and run the followwing commands:

    pip install pyqt numpy scipy matplotlib pyopengl-accelerate msgpack zmq pygame

In Microsoft Windows you can also right-click and select "Run as Administrator" for the supplied file: 

    install-required-modules-windows-run-as-administrator.bat

## Installation instructions for Windows, Linux and MacOS: Anaconda
Another way to start using the BlueSky source code is to install a Python distribution such as [Anaconda](https://www.continuum.io/downloads). BlueSky runs both in Python 3. For the Windows and Linux versions of Anaconda you also have to choose between 64-bits and 32-bits, 64-bits is recommended. Anaconda also provides a stripped-down version of their distribution (Miniconda), which only installs python and the conda installation tool. You can also use miniconda, but this requires manual installation of more dependencies. As such, using the full distribution of Anaconda is recommended. The default destination for Anaconda is in your home directory, which also works fine for BlueSky.

In addition to the basic installation of Anaconda, BlueSky also requires you to install a couple of additional libraries. You can use the _conda_ command-line tool for this. In a terminal (in Windows: command line or PowerShell), execute the following commands:

     conda install pyopengl-accelerate

If you have the stripped-down version of Anaconda you need more packages:

    conda install pyqt numpy scipy matplotlib pyopengl-accelerate msgpack pyzmq

Conda does not know the pygame library. The pygame versions use a single process version of the GUI with less requirements in your hardware. For example you think your computer might not be able to run the lateste OpenGL version of BlueSky you need pygame grahics library (based on SDL):

    pip install pygame

After this you're all set. Download the BlueSky source from GitHub by cloning, forking, or just downloading the zip file [here](https://github.com/ProfHoekstra/bluesky/archive/master.zip). Instructions to run BlueSky are described in the next [[chapter|Running BlueSky]].

## Alternative Options

### MacOS: MacPorts
If you prefer you can also install the required dependencies using MacPorts. Assuming you already have MacPorts installed, use _port_ to install the following additional dependencies:

    sudo port install py36-pyqt5 py36-opengl-accelerate py36-game

### Linux: Your distribution's package manager
Each Linux distribution has its own package management software. You can use it to install the required dependencies for BlueSky. Typically python is already available by default on a Linux system. In addition, BlueSky relies on pyqt>=4.7, PyOpenGL>=3.1.1, numpy, scipy, matplotlib, and optionally pygame.