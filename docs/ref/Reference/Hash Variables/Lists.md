# Lists

## Hash Variables for List Information

Omnis provides several hash variables that store information about lists, such as the current list name, line numbers, and selection status. These variables are affected by all types of lists including local lists, format lists, library list variables, and list fields defined as part of a file format.

### Available Hash Variables

- `#CLIST` - Name of the current list
- `#LM` - Maximum number of lines in a list
- `#L` - Current line number
- `#LN` - Total number of lines in the current list
- `#L1` to `#L8` - Built-in list variables
- `#LSEL` - Selection status of the current line

---

## #CLIST

Read-only string variable that stores the name of the current list. The eight built-in lists are held as `"#L1"` to `"#L8"` (as strings).

---

## #L

Numeric variable that stores the line number of the current line in the current list.

### Behavior

- `#L = 0` if there is no current line or the current list is empty
- The value of `#L` is updated when a different line in the list is made current
- `#L` is unchanged by list commands such as `Merge lists`, `Sort lists`, and `Add line to list`
- A `Calculate #L as...` command is the normal way to change `#L` within a procedure
- The `Search list` command searches the list and sets `#L` to the first line number that matches the search condition, then loads the values from the selected line into the CRB
- You can set `#L` to greater than `#LN` or less than 0 if needed

---

## #L1 to #L8

List variables `#L1` to `#L8` allow you to create list structures in memory without the need to declare variables or create file format fields.

### Characteristics

- Initialized to empty
- Values are retained between libraries and are global
- Each list must be made current using the `Set current list` command before defining the fields for the columns using `Define list`

---

## #LM

Numeric variable that stores the maximum number of lines to be stored in a list.

### Behavior

- Each list stores its own `#LM` value, which defaults to 100,000,000
- By changing the value of `#LM`, you can limit the number of lines held in a list
- The number of lines you can store is also limited by the available memory
- When lines are added to a list, the flag can be tested; a flag false indicates that either the `#LM` or memory limits have been exceeded

---

## #LN

Read-only numeric variable that stores the current number of lines in the current list.

### Behavior

- Each list stores its own value of `#LN`
- Its value is changed as lines are added to or deleted from the list
- You can specify its value with the `Set final line number` commandâ€”this can be used to truncate the list or add blank lines to the end
- `#LN` cannot be given a negative value or be set greater than `#LM`

---

## #LSEL

Read/write boolean variable that stores the selection status of the current line in the current list.

### Behavior

- `#LSEL = 1` if the current line (`#L`) of the current list (`#CLIST`) is selected
- Its value is changed by the `Select list line(s)` and `Deselect list line(s)` commands
- Its value is also changed by the user clicking on the list field