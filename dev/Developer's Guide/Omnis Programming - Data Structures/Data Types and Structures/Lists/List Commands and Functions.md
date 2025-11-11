# List Information Access

You can get all this information for any list using a dot notation expression (see the section on Dot Notation Expressions below). The hash variables below (with dot notation attribute alternatives) only let you access the current list.

## Hash Variables

### `#L` or `$line`

Indicates the currently selected line in the current list. You can assign it a value with the `Calculate` command, the `Search list` command, or by user input when the user clicks on a line in the associated list field.

### `#LM` or `$linemax`

Holds the maximum number of lines allowed in the list. It is set to an arbitrary large number by default, but you can set it to a new number to restrict the line count for that list (see above example).

### `#LN` or `$linecount`

Holds the number for the last line in the list. You can change this with `Set final line number`.

### `#CLIST`

The current list name. Set by Omnis. Read only.

### `#LSEL`

Indicates whether a line in the list is selected. You can select a line interactively through a field or by one of the `Select list lines` commands in a procedure.

## List Commands and Functions

See the Omnis Reference manual for a complete reference to the commands that apply to lists.

Three useful list functions are `lst()`, `tot()`, and `totc()`.