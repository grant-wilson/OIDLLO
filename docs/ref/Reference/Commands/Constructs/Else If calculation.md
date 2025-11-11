# Else If calculation

Evaluates an alternative condition when the preceding `If` statement is false, allowing for multiple conditional branches in your code logic.

**Platform:** All

**Parameters:** Calculation

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Else If calculation
```

## Description

This command is used after an `If` command to mark the beginning of commands which are executed if the condition in the preceding `If` command is false and the calculation in the `Else If` command evaluates to true.

In the example below, the value of `SEX` is tested against the condition specified in the `If` statement. If the condition fails, control branches to the first `Else If` statement in the procedure. If the condition again fails, control branches to the `Else` command.

## Example

```omnis
If SEX='M'
  OK Message {Record is MALE}
Else If SEX='F'
  OK Message {Record is FEMALE}
Else
  OK Message {Sex unknown for this record}
End If
```

## See also

`Else`, `If calculation`