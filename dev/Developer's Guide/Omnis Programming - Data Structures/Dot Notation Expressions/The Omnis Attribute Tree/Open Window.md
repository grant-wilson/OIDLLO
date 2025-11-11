# Open Window

An open window is a window that you have actually opened on the screen at runtime. The attributes of the open window are a combination of the attributes of the window format and window header types, but there is no direct relationship through the attribute tree. Rather, the window and window header objects contribute initial values to the attributes when you open the window. You can then change those attributes as a user or with procedures, but you cannot save the changes to the actual format definition without using the Store window command in a procedure.

## Open Window Attributes

Each open window has the following set of attributes:

- `$backcolor`
- `$backpattern`
- `$bobjs`
- `$closebox`
- `$controlproc`
- `$drop`
- `$format`
- `$formatdata`
- `$growbox`
- `$height`
- `$horzscroll`
- `$hsplitbar`
- `$hscroll`
- `$left`
- `$minimizebox`
- `$minimized`
- `$name`
- `$objs`
- `$showtitle`
- `$startfield`
- `$style`
- `$title`
- `$top`
- `$width`
- `$vertscroll`
- `$vscroll`
- `$vsplitbar`
- `$zoombox`

### Format and Title

- The format containing the window (`$format`)
- The current window title (`$title`) and whether to show the title (`$showtitle`)

### Size and Position

- The window size and position (`$top`, `$left`, `$height`, `$width`)

### Style and Controls

- The window style (`$style`: title, dialog, palette, and so on)
- The controls for the window (`$closebox`, `$growbox`, `$zoombox`, `$minimizebox`)

### Scrolling

- The scrolling setup (`$horzscroll`, `$vertscroll`)
- The scrolling position of the window background within the frame (`$hscroll`, `$vscroll`)

> **Note:** A value of 200 for `$hscroll` means that there are 200 pixels of background to the left of the left-hand edge of the window frame. A value of 60 for `$vscroll` means there are 60 pixels of background above the top edge of the frame. Using these values, you can scroll the background of the window even if the window doesn't have scroll bars. Note that if you use a pushbutton to do this, Omnis will always scroll the button into view regardless of where you place it by scrolling.

### Split Bars

- The split bar setup (`$hsplitbar`, `$vsplitbar`)

### Appearance

- The background color and pattern (`$backcolor`, `$backpattern`)

### Additional Attributes

- The control procedure for the window (`$controlproc`)
- The binary representation of the data for the window (`$formatdata`)
- The groups of foreground (`$objs`) and background (`$bobjs`) detail objects
- The first enterable field in the window (`$startfield`)
- The drop mode for drag-and-drop, what you can drop (`$drop`)