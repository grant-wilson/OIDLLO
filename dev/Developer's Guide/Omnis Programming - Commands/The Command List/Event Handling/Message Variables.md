# Message Variables

Message variables tell you about the action of the user in the window. They are Boolean hash variables, taking the value `kTrue` or `kFalse` depending on the event. You use message variables in almost every user-interfaced-related procedure to handle the basic events of the user interface such as entering and leaving fields, mouse events, and keypresses. See the Omnis Reference manual for detailed explanations and examples of these variables.

Several dot notation attributes in the library preferences object control whether Omnis generates events that set certain message variables.

## Field Events

The field events let you handle user actions on fields. These events always occur.

- **`#BEFORE`**, **`#BEFORE1`**, **`#BEFORE2`** — true if the user is about to enter data in a field; `#BEFORE1` if this is the first time; and `#BEFORE2` if not for the first time

- **`#MODIFIED`** — true if the user changed the data in the field

- **`#AFTER`** — true if the user is leaving the field

- **`#CLOSE`** — true if the user clicks on the window close box

- **`#HSCROLLED`**, **`#VSCROLLED`** — true if the user has scrolled horizontally or vertically, respectively

- **`#INSIDE`**, **`#LCHANGED`** — true if the field is in a table and the field receives a message; this lets you know the field is part of a table and what specific sort of event is happening

- **`#TOTOP`**, **`#TOTOP1`**, **`#TOTOP2`** — true when the window is brought to the fore; `#TOTOP1` is true when this is the first time, and `#TOTOP2` is true otherwise

### Status Events

There are several field-related events that appear only if `lib.$prefs.$statusevents` is true:

- **`#ENABLED`**, **`#DISABLED`** — true if the field is enabled or disabled, respectively

- **`#SHOWN`**, **`#HIDDEN`** — true if the field is visible or invisible, respectively

## Pushbutton Events

The pushbutton events detect when the user has pushed one of the standard pushbuttons. These events always occur.

- `#CANCEL`
- `#DELETE`
- `#EDIT`
- `#FIND`
- `#INSERT`
- `#INSERTCV`
- `#NEXT`
- `#OK`
- `#PREVIOUS`

## Keypress Events

The keypress events detect a keypress:

- `#ALT`
- `#CANCEL` (escape or Cmnd-period)
- `#COMMAND`
- `#CTRL`
- `#ENTER`
- `#OPTION`
- `#RETURN`
- `#SHIFT`
- `#STAB`
- `#TAB`

If `lib.$prefs.$keyevents` is true, you also have the variable `#KEYPRESS`, which is true if the user presses any key at all. This lets you trap all keypresses.

The `$KEY` and `$SKEY` variables hold the value of the most recent key pressed, with `$KEY` holding normal characters and `$SKEY` holding a set of predefined constants for special characters (see the key constants in the Omnis Reference).

## Mouse Events

The mouse events detect one of several mouse actions. This first group appears if `lib.$prefs.$mouseevents` is true.

- `#MOUSEUP`
- `#MOUSEDOWN`
- `#HOLD`
- `#MOUSEENTER`
- `#MOUSELEAVE`

**ℹ️ Note:** The `#MOUSEENTER` and `#MOUSELEAVE` events do not distinguish between separate rows of a table field.

### Right Mouse Button Events

Right mouse button events appear if `lib.$prefs.$rmouseevents` is true.

- `#RMOUSEUP`
- `#RMOUSEDOWN`
- `#RMOUSEHOLD`

**ℹ️ Note:** On the Macintosh, a combination of Option and clicking the mouse generates an `#RMOUSEDOWN` event but not an `#OPTION` or `#MOUSEDOWN` event.

### Other Mouse Events

The other mouse events always appear:

- **`#CLICK`** — true for single clicks

- **`#DCLICK`** — true for double clicks

- **`#WCLICK`** — true if the top window has Allow clicks behind set true and the user clicked on a user-defined window behind the top window; that is, a window click to bring the back window to the front

See the section on drag-and-drop programming below for message variables associated with drag-and-drop events.

---

**⚠️ Performance Tip:** To speed up event processing, turn off the `$keyevents`, `$mouseevents`, `$rmouseevents`, and `$statusevents` preferences except when required. The checking for these events can slow processing a great deal.