# Else

Marks the beginning of commands to execute when the preceding `If` condition is false.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Else
```

This command is used after an `If` command to mark the beginning of commands which are carried out if the condition in the preceding `If` command is false.

In the example below, the value of `SEX` is tested against the condition specified in the `If` statement. If the condition fails, control branches to the first `Else If` statement in the procedure. If the condition again fails, control branches to the `Else` command.

```omnis
If SEX='M'
   OK Message {Record is MALE}
Else If SEX='F'
   OK Message {Record is FEMALE}
Else
   OK Message {Sex unknown for this record}
End If
```

**See also:** `Else If`, `If calculation`, `Switch`