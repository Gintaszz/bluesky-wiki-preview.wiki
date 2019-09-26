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
- pyqt>=4.7
- PyOpenGL>=3.1.1
- pygame.


# Install Python 3

There are three installation options for python (two for windows)
* Manual installation of python from [Python.org](https://www.python.org/downloads/, recommended for Windows only) Select Python 3.6 (and not Python 3.7) as pyopengl-accelerate is not yet compatible with Python 3.7 and will not install.
* Installation using the native package manager of the OS (recommended for Linux only)
* Installation of a python application bundle such as Anaconda or Miniconda (all platform)


## Windows

Install Python from [Python.org](https://www.python.org/downloads/). In the Windows installer the PATH to be added.  Python will also install the python package manager pip. To install the modules use the `pip install 'modulename'` in a Console with sufficient rights (**administrator**). Then open a Console (or in Windows Run a Command Prompt as Administrator) and run the following commands:

    pip install pyqt pyqtwebengine numpy scipy matplotlib pyopengl pyopengl-accelerate msgpack zmq pygame pandas   

In Microsoft Windows you can also right-click and select "Run as Administrator" for the supplied file: 

    install-required-modules-windows-run-as-administrator.bat

**Note** For Python version 3.6 and lower, `pyopengl-accelerate` will get successfully installed. For Python version 3.7, the installation of `pyopengl-accelerate` fails with an error message _Microsoft Visual C++ 14.0 is required_. This, however, does not affect the normal run of BlueSky.  


## Mac OS 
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

You can also use the Anaconda or Miniconda Python distribution. Please see later section.


## Linux
Each Linux distribution has its own package management software. You can use it to install the required dependencies for BlueSky. Make sure to have all the dependency libraries installed.


## Anaconda or Miniconda (all OS)
Another way to start using the BlueSky source code is to install a Python distribution such as [Anaconda](https://www.continuum.io/downloads) or [Miniconda](https://docs.conda.io/en/latest/miniconda.html). Make sure the Python 3 version of these distributions is installed. Miniconda is a stripped-down version of the Anaconda, where more libraries need to be installed manually. 

### Anaconda
After installation, open Anaconda Prompt (or shell console) and run following command to install additional libraries:

     pip install pyopengl pyopengl-accelerate pygame pyqtwebengine

### Miniconda
After installation, open the Prompt (or shell console) and run following commands to install additional libraries:

    conda install pyqt numpy scipy matplotlib pandas
    pip install msgpack pyzmq pygame pyqtwebengine


# Get BlueSky

1. Clone the BlueSky source repository:

        git clone https://github.com/ProfHoekstra/bluesky.git

2. Download a zip file of the main branch:  

    https://github.com/ProfHoekstra/bluesky/archive/master.zip. 



# Troubleshoot

##  'xcb' plugin for OpenGL could not be found

This is a specific error with Anaconda on some Linux. Running BlueSky gives you an error saying that the 'xcb' plugin for OpenGL could not be found. You can fix this by adding the following to your console profile file (either `~/.bashrc`, `~/.profile`, or `~/.bash_profile`):

    export QT_PLUGIN_PATH=/usr/lib/x86_64-linux-gnu/qt5/plugins/platforms/

Possibly, your conda files also need updating, which can be performed by following [these](http://docs.glueviz.org/en/stable/known_issues.html#d-viewers-not-working-on-linux-with-pyqt5) instructions.



