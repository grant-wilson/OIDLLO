# OLE and DDE Integration

## OLE Drag and Drop

You can drag objects from other applications into Omnis Picture fields. There are three possible situations with the following consequences:

### No keys held down
Move the object to create an embedded object

### CTRL key held down
Copy the object to create an embedded object

### CTRL and Shift keys held down
Create a linked object

## DDE

Dynamic Data Exchange (DDE) is a Windows facility similar to OLE that lets Omnis exchange data and commands with other programs running in the Windows environment.

The Dynamic Link Library `DDEML.DLL` must be present in the Omnis or Windows directory in order to use DDE functions. This file comes with Windows 3.1.

### Client Mode

To set up a conversation as the client, Omnis uses the `Open DDE channel` command. An acknowledgment from the server confirms that the conversation can take place, and then Omnis issues the transactions using commands such as `Request field`, `Send command`, and so on.

### Server Mode

Before Omnis can act as a server, the `Set server mode` command lets Omnis respond to certain requests and commands from a DDE client.