# Set final line number

This command explicitly sets the value of `#LN` by specifying a line number or a calculation. Omnis expands or contracts any list as necessary and maintains the value of the `#LN` field as the last line number.

**Platform:** All

**Parameters:** Line number (can be a calculation)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Set final line number [{line-number}]
```

## Description

If the number of lines in the list is less than the number set for the variable `#LN`, Omnis adds empty lines to the end. If the number of lines is greater than `#LN`, Omnis shortens the list and reduces the memory needed by the list.

The `Set final line number` command can be used to speed up list handling by using the final line number to shorten lists. The list is effectively cleared of data when the line number parameter is left blank (or evaluates to zero).

## Examples

```omnis
Calculate #1 as 0
Set current list #L1
Define list {#1}
Repeat
    Calculate #1 as #1+1
    Add line to list
Until #1>100
Set final line number {50}
OK message {List has [#LN] lines}
```