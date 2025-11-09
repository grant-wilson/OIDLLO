# End Switch

Terminates a `Switch` statement and defines the point where procedure execution continues after each `Case` statement.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
End Switch
```

When a `Switch` statement is executed, the initial expression is evaluated only once. Program flow then proceeds to the matching `Case` statement, executes its code block, and jumps directly to the `End Switch` command. If no cases match, the `Default` block (if present) is executed before continuing at `End Switch`.

## Examples

```omnis
Switch X
  ; initial expression, evaluated only ONCE
  
  Case 1
    ; expression evaluates to 1, i.e. X=1
    ; do something, jump to End switch
  
  Case 4
    ; expression evaluates to 4, i.e. X=4
    ; do something different, jump to End switch
  
  Default
    ; expression evaluates to neither of above -
    ; do default thing

End Switch
```

## See Also

`Switch`, `Case`, `Default`