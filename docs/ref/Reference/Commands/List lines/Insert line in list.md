# Insert line in list

Inserts a new line at a specified position in a list, moving existing lines down.

**Platform:** All

**Parameters:**
- Line number (optional, can be a calculation, default is current line)
- Field values (optional, comma-separated values)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Insert line in list [{[line-number] [(value1[,value2]...)]}]
```

## Description

This command takes the current field values and inserts them at a particular line in the list. The new line is inserted before the specified line and all the lines below the specified line are moved down one place.

If a set of comma-separated values is included as a parameter, these values are read (in order) into the columns of the new line. In this case, the field names for the columns are not used to specify the data for the new line.

The line number can be specified using a calculation. However, if the parameter for the command is empty or evaluates to zero, the current line is used, that is, the field values are inserted at the current line and all other lines are moved down one place.

If there is no current line (`#L = 0`), the field values are added at the end of the list. If the line is beyond the current end of the list (for example, the `#L` given is greater than `#LN`), then the `Insert line in list` command is equivalent to the `Add line to list` command. 

The flag is cleared if the list is already at its maximum size (`#LM`).

## Examples

**Example 1: Inserting values directly**
```omnis
Define list {BOOL,NUM,CHAR}
Insert line in list {('Yes',#1,'Good')}
```

**Example 2: Inserting lines using a calculation loop**
```omnis
; in this example a calculation is repeated and a line
; inserted into the list until the list contains 50 lines
Set current list #L2
Define list {#10,#S4}
Calculate #10 as 1
Repeat
    Calculate #S4 as rnd(1/#10,6)
    Insert line in list
    Calculate #10 as #10+1
Until #10>50
Set final line number {50}
Redraw lists (All windows)
```

**Example 3: Inserting a line between existing lines**
```omnis
; in this example two values are added to the list
; and a third is inserted between them
Set current list #L8
Define list {NAME}
Insert line in list {('John')}
Insert line in list {('Mary')}
Calculate #L as 2
; sets the current line as line 2
Insert line in list {('Piggy')}
Redraw lists (All windows)
```