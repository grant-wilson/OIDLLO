# Queue click

Queues a "mouse click" event on a specified field, simulating a user-generated mouse click/drag operation. The specified field will receive focus and can include click positions within the field.

**Platform:** All

**Parameters:** 
- Shift (optional)
- Command/Ctrl (optional)
- Field name or number
- Selection point or Start value, end value (optional)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Queue click [([Shift][,Command/Ctrl])] {field-name|number [(selection-point|start-value,end-value)]}
```

## Description

This command simulates a mouse click/drag operation on a field. The command takes a field name or number as a parameter, including the click positions within the field (that is, Start Row, Finish Row for lists and Start Character, Finish Character for text field selection).

There are options for including up to three modifier keys (Shift, Ctrl for Windows, Cmnd for Macintosh) along with the click.

The field name is the name of the field, not the name of the procedure associated with the field (`$name`, not `$fieldname`). It's important to make this distinction, as the field number corresponds directly to the procedure number, but the names may be completely different.

## Queue click on Edit fields

A range can be specified, for example, for `field-name (2,5)`, the characters within cursor positions 2 to 5 will be highlighted (that is, characters 3 to 5). Note that cursor position 0 is to the left of character 1, and cursor position 1 is to the right of character 1 (or to the left of character 2).

If Shift is selected and 5 is passed as the selection point, all characters between the current cursor position and cursor position 5 will be highlighted.

The two parameters act as a "click on, then drag to" key operation.

```omnis
Queue click {field-name (7,2)}
; Characters 3 to 7 will be highlighted

Queue click {field-name (5,9)}
; Characters 6 to 9 will be highlighted

Queue click (Shift) {field-name (8)}
; Current cursor is at 15
; Characters 9 to 15 will be highlighted

Queue click (Shift) {field-name (22)}
; Current cursor is at 15
; Characters 16 to 22 will be highlighted

Queue click (Shift) {field-name (7,9)}
; Current cursor is at 15
; Characters 10 to 15 will be highlighted

Queue click (Shift) {field-name (9,7)}
; Current cursor is at 15
; Characters 8 to 15 will be highlighted
```

## Queue click for lists

A range can be specified, for example, for `list-name (2,5)`, the lines 2 to 5 will be selected (if Show selected lines attribute is set), and `#L` will be set to 2. A `#CLICK` message is sent to the field and control procedures after the specified lines have been selected.

```omnis
Queue Click {List-name (7,3)}
; Lines 7 to 3 will be selected, #L will be set to 7

Queue Click {List-name (2,9)}
; Lines 2 to 9 will be selected, #L will be set to 2

Queue Click (Shift) {List-name (12)}
; The lines from #L to 12 will be selected, #L doesn't change

Queue Click (Shift,Command/Ctrl) {List-name (13)}
; Line 13 will be selected and lines already selected will stay selected.
; #L doesn't change

Queue Click (Shift,Command/Ctrl) {List-name (4,8)}
; Lines 4 to 8 will be selected and lines already selected will stay selected.
; #L doesn't change
```

## Queue click for pushbuttons

The pushbutton is activated, and a `#CLICK` message is generated as if the user had clicked on the button.

## Queue click for Radio buttons and check boxes

The field or group of fields is checked/unchecked accordingly, and a `#CLICK` message is generated. Procedures behind radio buttons and check boxes run as if the user had clicked on the window fields.