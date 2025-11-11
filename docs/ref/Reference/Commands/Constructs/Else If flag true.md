# Else If flag true

This command follows an `If` statement and provides a marker before a series of commands which have to be carried out if the flag is true and if the value does not meet the condition specified in the `If` statement.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Else If flag true
```

## Description

The `Else If flag true` command is used within conditional logic structures to test whether the flag is set (true) when the initial `If` statement condition is not met. This allows you to execute a specific block of commands when the flag has a value of 1, without satisfying the original `If` condition.

## Example

```omnis
; the Yes/No message is used to set or clear the flag
Yes/No message {Set flag with Yes or No}
If flag false
    OK message {flag is 0}
Else If flag true
    OK message {flag is 1}
End If
```

## See also

`If calculation`, `Else If calculation`