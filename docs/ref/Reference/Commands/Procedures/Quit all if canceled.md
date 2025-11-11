# Quit all if canceled

Quits all running procedures when the user clicks the Cancel button in a working message dialog box.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Quit all if canceled
```

## Description

This command quits all procedures that are running when the user clicks a Cancel button inside a working message dialog box. The keyboard equivalent to the Cancel pushbutton is the Escape key in Windows or Cmd-period on macOS. 

Note that the test for cancel is carried out at the `Working message` command only if the `Disable cancel test at loops` command has first been executed.

## Example

```omnis
Begin reversible block
Disable cancel test at loops
End reversible block
Repeat
   Working message (Cancel box, Repeat count)
   Quit all if canceled
   Calculate #1 as #1+1
Until #1=200
OK message {Finished procedure, counter = [#1]}
```

## See also

- `Disable cancel test at loops`