# For field value

Iterates through a numeric range, incrementing a field or variable by a specified step value until the end value is reached.

**Platform:** All

**Parameters:**
- Field name or variable
- Start value
- End value
- Step value (default is 1)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
For field-name from start-value to end-value step step-value
```

This command marks the beginning of a For loop which allows a set of procedure commands to be repeated a number of times. The field is used as a counter and is automatically incremented by the step value each time the `End For` statement is reached.

The values involved must all be numbers, preferably integers. If the start value is greater than the end value, and the step value is positive, then the command will perform no loops. Similarly, no loops are performed if the start value is less than the end value, and the step value is negative.

The `Jump to start of loop` command can be used in the For loop to continue the next iteration of the loop. Similarly, the `Break to end of loop` command can be used to exit the loop prematurely.

## Examples

```omnis
Calculate %START as #CT
For #1 from 1 to 50 step 2
    ; do something
End For
Calculate %FINISH as #CT
OK message {Time for 25 is [(%FINISH-%START)/60]}
```

The following example achieves the same result using a While loop:

```omnis
Calculate #1 as 1
Calculate %START as #CT
While #1<=50
    ; do something
    Calculate #1 as #1+2
End While
Calculate %FINISH as #CT
OK message {Time for 25 is [(%FINISH-%START)/60]}
```

## See also

`For each line in list`, `End For`, `Jump to start of loop`, `Break to end of loop`