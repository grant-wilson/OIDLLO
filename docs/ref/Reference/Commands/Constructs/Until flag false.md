# Until flag false

Terminates a `Repeat...Until` conditional loop if the flag is false; execution continues with the command following the `Until` command. If the flag is true, execution continues with the command following the `Repeat` command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Until flag false
```

## Description

This command terminates the `Repeat...Until` conditional loop if the flag is false; execution continues with the command following the `Until` command. If the flag is true, execution continues with the command following the `Repeat` command.

## Examples

```omnis
Repeat
   Working message (Repeat count)
   Yes/No message {Continue with loop?}
Until flag false
```

## See also

`Repeat`, `Until flag true`