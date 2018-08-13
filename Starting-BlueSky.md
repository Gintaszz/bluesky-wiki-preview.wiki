Start BlueSky by running BlueSky.py as a Python file. BlueSky tries to open the file settings.cfg, which is located in the root folder, next to BlueSky.py. The first time you run BlueSky, the settings.cfg file will not exist yet, and you will see the following message in your interpreter:

> No config file settings.cfg found in your BlueSky starting directory!
> 
> This config file contains several default settings related to the simulation loop and the graphics.
> 
> A default version will be generated, which you can change if necessary before the next time you run BlueSky.
> 
> BlueSky has several user interfaces to choose from. Please select which one to start by default.
> 
> You can always change this behavior by changing the settings.cfg file.
> 
> 1. QtGL:    This is the most current interface of BlueSky, but requires a graphics card that supports at least OpenGL 3.3.
> 
> 2. Pygame:  Use this version if your pc doesn't support OpenGL 3.3.
> 
> Default UI version: 
> 

Make a choice for the standard GUI for BlueSky. If your PC supports OpenGL 3.3, the QtGL is preferred.

After you make a choice for the GUI, a settings.cfg file is created automatically. This can take a minute or so. You can see the progress printed on the screen. The next time that you start BlueSky, this is not necessary anymore. 

Note: if you prefer to run the other GUI, regardless of your settings.cfg file, you can also run BlueSky_pygame.py or BlueSky_qtgl.py. 

![Main](images/bluesky_main.png)

If you use QtGl, BlueSky will start and look similar to the image above. The BlueSky interface consists of several elements: 
* Main mapview (yellow)
* Command line (red)
* Text Output (cyan)
* Simulation Controls (blue)
* Simulation State (green)
* Camera Controls (magenta) 