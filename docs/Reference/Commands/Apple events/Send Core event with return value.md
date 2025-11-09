# Send Core event with return value

Sends a Core event to the current event recipient and accepts a return value. The flag is set if the event is accepted.

**Platform:** macOS

**Parameters:**
- Field name or variable (to receive the return value)
- Core event message
- Parameters list (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Send Core event with return value field-name {event-message [(parameter1[,parameter2]...)]}
```

## Description

This command sends a Core event to the current event recipient and accepts a return value. The flag is set if the event is accepted. This command is similar to `Send Core event`, but allows you to capture the returned value in a field or variable.

### Get data Event

The `Get data` event sends a request to the current recipient and returns data to the specified field or variable.

```omnis
Send Core event with return value FIELD {Get data ('TARGETFIELD')}
```

```omnis
Send Core event with return value LBOOL1 {Get data ('Container1')}
; Container1 is the data container in the target Lib
If LBOOL1
   OK message {He does!}
Else
   OK message {Sorry, not today}
End If
```

### Do Script Event

The `Do script` event allows you to execute a script in a remote application (for example, a macro in a spreadsheet) and return a value to Omnis.

```omnis
Local variable LBOOL1
Use event recipient {HYPERCARD}
; Previously prompted for, and tagged
Send Core event with return value LBOOL1 {Do script (LSCRIPT)}
```

The result of the HyperCard Answer script (`LSCRIPT`) is a value Yes/No which is returned to the Omnis source library in the local field `LBOOL1`.

## Notes

When a script is sent to Omnis, the syntax of the commands is defined by what is shown in the procedure design window. In freetype entry mode, scripts can be created in Omnis and transferred via the clipboard to your chosen application.

When sent to another Apple application, such as HyperCard, a script must use the syntax of that application.

## See also

- `Send Core event`