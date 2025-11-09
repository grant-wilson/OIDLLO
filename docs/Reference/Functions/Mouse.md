# Mouse Functions

When mouse events are enabled using the `$MouseEvents` library preference item, the mouse functions return information about the position and button status of the mouse pointer.

Functions in this category: `mousedn()`, `mouseover()`, `mouseup()`, `rmousedn()`, `rmouseup()`

## mousedn()

**Syntax:**

```omnis
mousedn()
```

Returns `true` if the mouse button is held down, otherwise returns `false`. This function returns a Boolean value describing the state of the mouse button (the left-hand mouse button under Windows). Note: this function takes no arguments.

**Example:**

```omnis
If #MOUSEDOWN
  Local variable LREF (Item reference)
  Set reference LREF to mouseover(kMItemref)
  Repeat
    ; increment field value while mouse is down
    Calculate M1 as M1+1 (Redraw field)
  Until not(mousedn())|not(mouseover(kMItemref)=LREF)
End If
```

**Note:** The repeat loop must terminate when the mouse moves off the button area.

## mouseover()

**Syntax:**

```omnis
mouseover(constant)
```

Returns information about the mouse position defined by a predefined constant at the instant the function is evaluated. The function only works in an "open" user-defined window (not reports or searches). Moreover, it returns references only for field objects and not background objects (text and graphic objects).

The mouse position is returned in a variety of ways depending on the constant used. The `constant` argument can be one of the following:

| Constant | Description |
|----------|-------------|
| `kMItemref` | Returns a reference to the object under the mouse. The open window itself can be returned as item 0 of the window. |
| `kMCharpos` | Returns the nth character in an edit field. |
| `kMLine` | Returns the line number for a list. |
| `kMHorz` | Returns the horizontal position of the mouse relative to the topmost open user-defined window; if no user-defined window is open, the relative position to the Omnis application window. |
| `kMVert` | Returns the vertical position of the mouse relative to the topmost open user-defined window; if no user-defined window is open, the relative position to the Omnis application window. |

## mouseup()

**Syntax:**

```omnis
mouseup()
```

Returns `true` if the mouse button is released after having been pressed, otherwise returns `false`. Note: this function takes no arguments.

## rmousedn()

**Syntax:**

```omnis
rmousedn()
```

Returns `true` if the right mouse button is held down (under Windows), or the Option key is held down while the mouse is clicked (on the Macintosh). Note: this function takes no arguments.

**Note:** If `rmousedn()` is `true`, then `mousedn()` is also `true`, but not vice versa.

## rmouseup()

**Syntax:**

```omnis
rmouseup()
```

Returns `true` if, after being pressed, the right mouse button is up (in Windows) or the mouse is up after it has been pressed with the Option key held down (on the Macintosh). Note: this function takes no arguments.