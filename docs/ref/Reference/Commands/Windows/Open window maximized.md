# Open window maximized

Opens a window to the maximum size of the application window.

**Platform:** All

**Parameters:**
- `window-name` - Window format name
- `parameter1, parameter2, ...` - Optional parameters list

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Open window maximized window-name [(parameter1[,parameter2]...)]
```

This command opens the specified window to the maximum size of the application window (the Finder window on the Macintosh). If the window is already open, this command resizes the window and brings it to the top, closing any working message at the same time. When reversed, this command restores the window to its original size. When this command is executed, a `#MAXIMIZED` event is not sent to the target window.

## Examples

```omnis
Open window maximized MyWin2
; full screen for data entry, etc.
Open window minimized MyWin2
; reduces window to an icon at the bottom of screen
```