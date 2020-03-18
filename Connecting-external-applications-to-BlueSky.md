Within BlueSky, the different components communicate with each other over tcp/ip using the [ZMQ](https://github.com/zeromq) library. Messages sent over these connection consist of nested dicts, lists, and numpy arrays. These data are serialised using the [MSGPack](https://github.com/msgpack) library. If you want your application to communicate with BlueSky, you have to use or reimplement BlueSky's [[Client]] class. If your application is also written in Python, the easiest way is to import and subclass BlueSky's Client class. An example of this is given below. In other languages you will have to make your own implementation.

# Example implementation: A simple text client
In this example we'll create a simple Qt window with an input line to enter stack commands that are sent to BlueSky, and a text box where echo lines coming from BlueSky are printed. A complete implementation can be found [here](https://github.com/TUDelft-CNS-ATM/bluesky/tree/master/extra/textclient).

This example consists of two parts: subclassing BlueSky's Client class, and creating a Qt window with two text boxes. In this example we use Qt because communications to and from BlueSky are performed asynchronously, which is difficult to do in a plain text console.

## Step 1: subclassing Client
To create your own client that is able to handle data coming from BlueSky, and can send commands back, you have to subclass BlueSky's client:
```python
   from bluesky.network import Client


   class TextClient(Client):
```
Your derived class should reimplement at least the `event()` function, which is called whenever a new event is received. This function takes three arguments: `name`, `data`, and `sender_id`. Here, `name` is a byte string which indicates the type of message coming in, `data` is the actual content of the event, and `sender_id` gives the unique id of the originating simulation node. In this example we will only catch `ECHO` messages.
```python
def event(self, name, data, sender_id):
    ''' Overridden event function to handle incoming ECHO commands. '''
    if name == b'ECHO':
        text = data['text']
        # Do something with text
```
In our example, we will make a second function that we can use to send commands back to BlueSky. These stack commands are simple text strings, sent using the `send_event` function, which takes two arguments: a byte string containing the event type, and the data to send, which in this case is a single python string.
```python
    def stack(self, text):
        ''' Stack function to send stack commands to BlueSky. '''
        self.send_event(b'STACKCMD', text)
```
The final action our subclassed client needs to perform is to periodically check for incoming data. In this example we'll use Qt's `QTimer` to periodically call the `receive` function of our client.
```python
from PyQt5.QtCore import QTimer

class TextClient(Client):
    def __init__(self):
        super().__init__()
        self.timer = QTimer()
        self.timer.timeout.connect(self.receive)
        self.timer.start(20)
```
Whenever receive gets incoming data, it will call the reimplemented `event` function to allow you to handle this incoming event.