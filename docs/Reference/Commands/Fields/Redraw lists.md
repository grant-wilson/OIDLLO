# Redraw lists

This command redraws the current list window field or all list fields. It updates the display of the current list field after a line has been deleted, changed, or a new one inserted, so that the screen list reflects the changes.

**Platform:** All

**Parameters:**
- `All windows` â€“ Redraws list fields in all open windows
- `All lists` â€“ Redraws all list fields
- `Selection only` â€“ Redraws only the highlighting of selected lines, not the contents

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Redraw lists [([All windows][,All lists][,Selection only])]
```

When Omnis executes `Redraw lists`, the selected line is scrolled into view and the visible lines are recalculated.

If neither `All windows` nor `All lists` is specified, only the fields on the top window which display the current list are redrawn.

The `Selection only` option causes the redraw to affect only the highlighting of the selected lines; the contents are not redrawn.

## Local fields and Tables

Omnis also redraws any fields which are local to the list field so that they will display the new values. It also redraws the tables associated with the current list.

## Example

```omnis
Open window LAYOUT
Set current list #L1
Define list {#1,#S1}
Calculate #10 as 42
Add line to list {(#10,CHR(#10))}
Redraw lists
```