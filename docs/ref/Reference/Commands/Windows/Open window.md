# Open window

Opens a specified window instance, or brings it to the front if already open.

**Platform:** All

**Parameters:**
- **Use v1 coordinates** (optional) - Shifts coordinate origin to top-left of screen (Mac only, for Omnis 7 v1.x compatibility)
- **Window format name** - Name of the window to open
- **left/top/right/bottom** (optional) - Numerical position values in pixels
- **/STACK** (optional) - Opens window offset from current top window
- **/CENTER** (optional) - Centers window on primary screen
- **Parameters list** (optional) - Parameters to pass to window's initialization procedure

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Open window [(Use v1 coordinates)] window-name [/left[/top[/right[/bottom]]]] [/STACK][/CENTER] [(parameter1[,parameter2]...)]
```

This command opens the specified window. If the window is already open, this command brings the window to the top, closing any working message at the same time.

The window is specified by selecting the required name from the parameters box. The position of the top-left corner can be specified by adding coordinates to the end of the window name as `/left/top`. Position is given in pixels, with the origin at `/0/0` (under the menu bar on Mac). By providing all four coordinates, you specify both the size and position of the window.

## Use v1 coordinates

This option affects the coordinates used on the Mac by shifting the origin to the top-leftmost pixel of the screen (above the menu bar), for compatibility with Omnis 7 version 1.x.

## STACK

The `/STACK` instruction causes the window to be opened approximately 12 pixels (the stack offset) to the right and down from the current top window. When a stacked window reaches the edge of the screen, it is placed back at the top of the stack, offset slightly from the first window.

## CENTER

The `/CENTER` option automatically centers the window on the primary screen and is useful when designing libraries for various screen sizes. The four window size coordinates can be included with the `/CENTER` option so that Omnis sizes and then centers the window.

> **Note for v2 users and translators:** In Omnis 7 version 1 and 2, the command parameters `CENTER` and `STACK` were not tokenized and caused problems for translators. In version 3 they are tokenized and should not cause further problems. However, if you have converted v1 and v2 applications to version 3, you must open any procedures containing the `Open window` command in the procedure editor to tokenize the `CENTER` and `STACK` parameters.

## Initialization Procedure and Parameters

When a window is opened, procedure zero for that window is run. In this procedure, you place commands which set up the conditions required by the window, such as Main file, lists, and so on. Just as with the `Call procedure` command, you can send parameters to the procedure. The values are passed to the procedure and used as described in the `Parameter` command.

Reversible blocks in the initialization procedure do not reverse until the window is closed, unlike a normal procedure whose reversible blocks reverse on termination of the procedure.

When `Open window` is used as part of a reversible command block, the command is reversible, although the order of the open windows on the desktop may not be the same after the command is reversed.

## Examples

```omnis
Open window WCLIENT/20/30
```

```omnis
Open window WPALETTE/[#1]/[#2]
```

```omnis
Open window WCLIENT/CENTER
```

```omnis
Open window WPALETTE/STACK
```

```omnis
Open window WCLIENT (#S1,#1,CO_NAME)
```