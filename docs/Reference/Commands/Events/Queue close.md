Queue close

All

Platform:
Parameters:
Syntax:

Reversible:

NO
Window format name

Queue close window-name

Flag affected:

NO

This command queues a "close window" event for the specified window as if the user had selected the close
option (system menu for Windows or close box for Macintosh).

If a window name is specified as the parameter, then that window is closed but no #CLOSE message is
produced. If the specified window is not open, the close event has no effect.

If no window name is given, the top window at the time of execution will be closed. In this case, a proper
#CLOSE message is generated.

