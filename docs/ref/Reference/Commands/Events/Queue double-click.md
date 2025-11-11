# Queue double-click

Queues a simulated mouse double-click event on a specified field, identical to a user-generated double-click. A double-click event always generates a `#CLICK` message before the `#DCLICK` message.

**Platform:** All

**Parameters:**
- `Shift` (optional) - Shift key modifier
- `Command/Ctrl` (optional) - Command (macOS) or Ctrl (Windows/Linux) key modifier
- `Field name or number` - Target field for the double-click event
- `Selection point or Start value, end value` (optional) - Position or range for selection

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Queue double-click [([Shift][,Command/Ctrl])] {field-name|number [(selection-point|start-value,end-value)]}
```

## Behavior by Field Type

### Queue double-click for edit fields

Double-clicks on text within an edit field will select the complete word. If a range is specified, all complete words falling within the start and end positions will be highlighted.

For example, if the text is:

```
Good books are the lifeblood of a master spirit
```

and the command is:

```omnis
Queue double-click {field-name (7,23)}
```

Then the selected text will be:

```
books are the lifeblood
```

### Queue double-click for list fields

Double-clicks on list fields will generate a `#CLICK` followed by a `#DCLICK` message. The behavior in other ways is the same as described for `Queue click`.

### Queue double-click for other field types

Pushbuttons, radio buttons, and check boxes behave in the same way as described in the `Queue click` command. No `#DCLICK` message is generated.

## Examples

```omnis
; procedure for pushbutton
If #CLICK
   Open window WCLIENTS
   Queue double-click {field2}
End If
; Opens a new window while in Enter data mode
; and selects all the text in field2
```