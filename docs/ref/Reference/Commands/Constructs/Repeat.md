# Repeat

The `Repeat` command repeats a command or a series of commands which are contained in a loop closed by an `Until` command. Each time the command is repeated, Omnis tests the condition attached to the `Until` command to ensure that the condition is true. If the condition is true, the commands in the loop are not executed and the command after the `Until` is executed. However, if the condition is false, Omnis jumps back to the first command following the `Repeat` command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Repeat
```

## Description

An error will result if there is a `Repeat` command without a matching `Until` command. 

Repeat loops always execute at least once. The `Repeat`...`Until` logic test is carried out at the end of the loop, after the commands in the loop are executed, whereas the `While`...`End While` logic test is carried out at the beginning of the loop.

## Example

```omnis
Repeat
   Open window WCHOOSE
   ; the WCHOOSE window allows the value of #S1 to be selected
   Enter data
   Close all windows
   Find on LETCODE (Exact match) {#S1}
Until flag true
```

## See Also

`While`, `End While`