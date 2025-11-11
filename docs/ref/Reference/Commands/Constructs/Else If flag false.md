# Else If flag false

Following an `If` command, this command provides a marker before a series of commands which have to be carried out if the flag is false.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Else If flag false
```

## Description

The `Else If flag false` command is used within conditional control structures to define a block of commands that should execute when the flag is false. This command must follow an `If` command and provides an alternative execution path based on the flag status.

This is particularly useful when you need to handle cases where a user cancels an operation or when a flag indicates that a previous operation did not complete successfully.

## Example

```omnis
Open window WCHOOSE
Enter data
If VALUE>=100
   Print record
Else If flag false
   ; User canceled in Enter data mode
   Close window WCHOOSE
End If
```

## See also

`If calculation`, `Else If calculation`