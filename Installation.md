In this page:
1. [Dependencies](#Dependencies)
2. [Install Python 3](#Install-Python-3)
3. [Get BlueSky](#Get-BlueSky)
4. [Troubleshoot](#Troubleshoot)

If you new to Python, please first go to [Install Python 3](#Install-Python-3) section first. 

# Dependencies
If already have a running Python 3 environment, the following Python libraries are required:

- scipy
- pandas
- matplotlib
- msgpack
- pyzmq
- pyqt>=5.10
- pyqtwebengine
- PyOpenGL>=3.1.1
- pygame.


# Install Python 3

There are three installation options for python (two for windows)
* Manual installation of python from [Python.org](https://www.python.org/downloads/), recommended for Windows and macOS. Select a recent version of Python. If the newest release is very fresh you might want to select the one before that, as it sometimes takes a while for all packages to be available through pip.
* Installation using the native package manager of the OS (Linux) or a 3rd-party package manager (macOS: macPorts, homebrew)
* Installation of a python application bundle such as Anaconda or Miniconda (all platforms) is also possible, but it can sometimes happen that packages installed with e.g. conda have issues (with BlueSky).


## Windows-specific installation steps

Install Python from [Python.org](https://www.python.org/downloads/). In the Windows installer the PATH to be added.  Python will also install the python package manager pip. To install the modules use the `pip install 'modulename'` in a Console with sufficient rights (**administrator**). Then open a Console (or in Windows Run a Command Prompt as Administrator) and run the following commands:

    pip install pyqt5 pyqtwebengine numpy scipy matplotlib pyopengl msgpack zmq pygame pandas   

In Microsoft Windows you can also right-click and select "Run as Administrator" for the supplied file: 

    setup-python.bat


## macOS 
It is not recommended to use the default Python distribution that comes with the Mac OS for BlueSky.
 
If you prefer you can also install the required dependencies using MacPorts. Assuming you already have MacPorts installed, use _port_ to install the following additional dependencies:

    sudo port install python39
    sudo port select --set python python39
    sudo port install py39-scipy
    sudo port install py39-pyqt5 +webengine
    sudo port install py39-matplotlib +qt5
    sudo port install py39-opengl
    sudo port install py39-game
    sudo port install py39-zmq py39-msgpack py39-pandas

You can also use the Anaconda or Miniconda Python distribution. Please see later section.


## Linux
Each Linux distribution has its own package management software. You can use it to install the required dependencies for BlueSky. Make sure to have all the dependency libraries installed.


## Anaconda or Miniconda (all OS)
Another way to start using the BlueSky source code is to install a Python distribution such as [Anaconda](https://www.continuum.io/downloads) or [Miniconda](https://docs.conda.io/en/latest/miniconda.html). Make sure the Python 3 version of these distributions is installed. Miniconda is a stripped-down version of the Anaconda, where more libraries need to be installed manually. 

### Anaconda
After installation, open Anaconda Prompt (or shell console) and run following command to install additional libraries:

     pip install pyopengl pygame pyqtwebengine

### Miniconda
After installation, open the Prompt (or shell console) and run following commands to install additional libraries:

    conda install pyqt numpy scipy matplotlib pandas pyopengl rtree
    pip install msgpack pyzmq pygame pyqtwebengine zmq


# Get BlueSky

1. Clone the BlueSky source repository:

        git clone https://github.com/TUDelft-CNS-ATM/bluesky.git

2. Download a zip file of the main branch:  

    https://github.com/TUDelft-CNS-ATM/bluesky/archive/master.zip. 



# Troubleshoot

##  'xcb' plugin for OpenGL could not be found

This is a specific error with Anaconda on some Linux. Running BlueSky gives you an error saying that the 'xcb' plugin for OpenGL could not be found. You can fix this by adding the following to your console profile file (either `~/.bashrc`, `~/.profile`, or `~/.bash_profile`):

    export QT_PLUGIN_PATH=/usr/lib/x86_64-linux-gnu/qt5/plugins/platforms/

Possibly, your conda files also need updating, which can be performed by following [these](http://docs.glueviz.org/en/stable/known_issues.html#d-viewers-not-working-on-linux-with-pyqt5) instructions.



