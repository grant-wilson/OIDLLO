# Until break

Terminates a repeat loop if the break command is detected, unless the break key itself is turned off with a `Disable cancel test at loops` command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Until break
```

## Description

This command terminates a repeat loop if the break command is detected unless the break key itself is turned off with a `Disable cancel test at loops` command. The break command is the Ctrl-Break key in Windows, or Cmd-period on the Macintosh. 

The `Until break` command does not perform a test. The repeat loop can be terminated by a `Break to end of loop` command within the loop.

## Example

```omnis
Set main file {f_prices}
Disable cancel test at loops
Repeat
    ; the only way out of this loop is to enter a price of zero!
    Open window W_enter_price
    Enter data
    If PRICE=0
        Break to end of loop
    End If
Until break
```

## See also

`Break to end of loop`, `Disable cancel test at loops`