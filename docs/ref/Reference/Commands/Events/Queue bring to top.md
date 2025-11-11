# Queue bring to top

Queues a "bring to top" event for the specified window as if the user had clicked on the named window with the mouse.

**Platform:** All

**Parameters:** Window format name

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Queue bring to top window-name
```

This command queues a "bring to top" event for the specified window as if the user had clicked on the named window with the mouse. The event brings the window to the fore, and produces proper `#WCLICK` and `#TOTOP` messages. If, at runtime, the specified window is not opened, the command will do nothing.

## Examples

```omnis
Open window W1
Open window W2
Queue bring to top W1
OK message {Top window is now [#TOP]}
```