# For each line in list

This command marks the beginning of a loop which processes the lines of the current list. The current list must be previously specified. The `For` loop is a convenient way to write `While`/`End While` loops to step through each line of a list.

**Platform:** All

**Parameters:**
- Selected lines only (optional) - When specified, the loop will skip over any lines that are not selected
- Descending (optional) - Steps through the list from a high line number to a low line number
- Start value - Line number of the list where execution begins (Long integer)
- End value - Line number of the list where execution ends (Long integer)
- Step value - Increment value for each iteration (default is 1, must be integer)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
For each line in list [([Selected lines only][,Descending])]
  from start-value to end-value step step-value
```

## Description

The Start value specifies the line in the list at which procedure execution of the `For` loop starts. The loop continues until the processed line exceeds or is equal to the End value. If the Step value is not specified, the default value of 1 is used. The values involved must all be integers.

The Descending option tells Omnis to step through the list from a high line number to a low line number. The Start and End values are swapped if the End value is less than the Start value.

The `Jump to start of loop` command can be used in the `For` loop to continue the next iteration of the loop. Similarly, the `Break to end of loop` command can be used to exit the loop prematurely.

`For each line in list` operates on the current list. The matching `End For` command will also operate on the current list. Unpredictable behavior will result if the current list is changed and NOT restored within the `For`/`End For` construct.

## Examples

```omnis
Prepare for print
Set current list F_LIST
For each line in list from 1 to #LN step 1
  Load from list
  Print record
End For
End print
```

The above example is equivalent to the following procedure:

```omnis
Prepare for print
Set current list F_LIST
Calculate #L as 1
While #L<=#LN
  Load from list
  Print record
  Calculate #L as #L+1
End While
End print
```

## See also

For field value, End For, Jump to start of loop, Break to end of loop