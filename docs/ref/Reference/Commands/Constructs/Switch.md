# Switch

The `Switch` command initiates a Switch statement, which is a procedure construct used to select a course of action from a set of options based on the value of a variable, expression, or calculation. It is similar to an If...Else If construct, although the performance of a Switch construct tends to be faster.

**Platform:** All

**Parameters:** Expression or calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Switch expression
```

## Description

The first line of the construction contains the `Switch` command, which defines the variable, expression, or calculation on which the choice of action will depend. Following the `Switch` command, the `Case` commands provide values which, if matched with the expression supplied in the `Switch` line, cause the procedures between case lines to be executed.

The expression in the `Switch` statement is evaluated only once at the beginning of the construct.

## Examples

```omnis
Switch #1
  ; initial expression, evaluated only once
  
  Case 100
    OK message {value is 100}
    ; Do something for value equal to 100
  
  Case 200
    OK message {value is 200}
    ; Do something for value equal to 200
  
  Default
    OK message {value is neither 100 nor 200}
    ; do default thing
    
End Switch
```

## See Also

`Case`, `Default`, `End Switch`, `Break to end of switch`