# Open window minimized

Opens a window in a minimized state as an icon at the bottom of the application window.

**Platform:** All

**Parameters:**
- Window format name
- Parameters list (optional)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Open window minimized window-name [(parameter1[,parameter2]...)]
```

This command opens the specified window as a minimized icon shown at the bottom of the application window (the Finder window on the Macintosh). If the specified window is already open, this command minimizes the window. When reversed, this command restores the window to its original size. When this command is executed, a `#MINIMIZED` event is not sent to the target window.

**Examples:**

```omnis
Open window MyWin1/20/30/270/230
; enter data, etc.
Open window minimized MyWin1
; reduces window to an icon at the bottom of screen
```