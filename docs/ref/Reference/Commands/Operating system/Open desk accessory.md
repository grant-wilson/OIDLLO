# Open desk accessory

Opens a specified desk accessory on Mac systems.

**Platform:** macOS

**Parameters:** Desk accessory name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Open desk accessory {desk-accessory-name}
```

This command opens a specified desk accessory. If Omnis is running under MultiFinder, this command opens a desk accessory while Omnis continues to run in the background. Without MultiFinder, the D/A opens immediately but cannot be used until Omnis stops running procedures and waits for an input from the user.

The flag is set if the command is successful, that is, the desk accessory is opened. If there is too little memory or the desk accessory is not found, the flag is cleared.

## Examples

```omnis
Yes/No message {Put this entry in SmartPad?}
If flag true
    Open desk accessory {SmartPad}
    If flag false
        OK message {Either there is too little memory or SmartPad is not installed}
    End If
End If
```