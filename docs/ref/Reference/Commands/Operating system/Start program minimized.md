# Start program minimized

Starts another application as a minimized icon, with an optional document or file to open.

**Platform:** Windows only

**Parameters:**
- `program-name` - The program's module name
- `document-name` - Optional. Document or file name (full pathname for document or file)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Start program minimized {program-name[ document-name]}
```

**Note:** If specifying `document-name`, add a space after `program-name`.

## Description

This command starts up another application as an icon. The program's module name and the full path for the document or file must be given, separated by one space character.

Additional parameters can also be passed, such as command line switches, by including them after the document name.

The flag is set if the program is found.

After running the program, Omnis has no way of determining whether it is running except by initiating a DDE conversation with it.

## Example

```omnis
; The Start... commands takes the general form:
; Start program... {program documentPATH}

Test if file exists {C:\winword\winword}
If flag true
  Start program minimized {winword C:\winword\work\readme.txt}
End If
```