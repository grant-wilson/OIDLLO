# Clear timer procedure

Clears or cancels the currently active timer procedure.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Clear timer procedure
```

## Description

This command clears or cancels the current timer procedure. Usually a timer procedure remains in operation until the library is closed or an error occurs. In a reversible command block, the effect of `Clear timer procedure` is reversed when the procedure terminates.

## Examples

```omnis
1. MENU
-------
Set timer procedure (60 sec) MENU/10 {Timer}
OK message {Now play the minute waltz!}

10. Timer
---------
OK message {Timer procedure triggered once only}
Clear timer procedure
```

## See also

Set timer procedure