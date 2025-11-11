# Disable enter & escape keys

Disables the Enter and Escape (or Cmd-period on macOS) keys during data entry, preventing users from using keyboard equivalents for OK and Cancel pushbuttons.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Disable enter & escape keys
```

This command disables the Enter and Escape (or Cmd-period on macOS) keys, which serve as keyboard equivalents for the OK and Cancel pushbuttons. It can be used during enter data mode to prevent the user from prematurely updating records by hitting the Enter key when attempting to start a new line, for example. The option will remain set until it is reversed with an `Enable` command, a new library is selected, or it is reversed as part of a reversible block.

Before using this command in a procedure that initiates an `Enter data` command, ensure that the user has some way of ending data entry, such as by installing an OK and a Cancel pushbutton, or by using a control procedure that detects the end of data entry.

## Examples

```omnis
Begin reversible block

Set library control procedure 36 {Edit control}
Disable enter & escape keys

End reversible block
Set main file {FCLIENTS}
Prepare for edit
Enter data
Update files if flag set
```