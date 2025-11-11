# Until calculation

This command terminates a `Repeat...Until` conditional loop specifying a calculation as the condition. The calculation is evaluated at the end of the loop and continues if the derived value is zero.

**Platform:** All

**Parameters:** Calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Until calculation
```

## Description

The `Until calculation` command terminates a `Repeat...Until` conditional loop by evaluating a calculation at the end of each iteration. The loop continues executing if the calculated value is zero, and terminates when the value is non-zero (true).

The calculation is evaluated after the loop body executes, ensuring the loop runs at least once before the condition is checked.

## Examples

```omnis
; This procedure prints 10 messages
Calculate #1 as 1
Repeat
  OK message {Loop number [#1]}
  Calculate #1 as #1+1
Until #1>=11
; Loop ends when #1 >= 11
```

## See also

`Until flag false`, `Until flag true`