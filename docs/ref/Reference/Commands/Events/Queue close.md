# Queue close

Queues a "close window" event for a specified window as if the user had selected the close option from the system menu (Windows) or close box (macOS).

**Platform:** All

**Parameters:** Window format name (optional)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Queue close window-name
```

When a window name is specified as the parameter, that window is closed but no `#CLOSE` message is produced. If the specified window is not open, the close event has no effect.

If no window name is given, the top window at the time of execution will be closed. In this case, a proper `#CLOSE` message is generated.