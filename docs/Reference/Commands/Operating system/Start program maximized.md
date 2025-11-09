# Start program maximized

Starts another application in a maximized window.

**Platform:** Windows only

**Parameters:**
- Program name
- Document or file name (full pathname for document or file) - optional

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Start program maximized {program-name[ document-name]}
```

**Note:** If specifying `document-name`, add a space after `program-name`.

This command starts up another application in a maximized window. Omnis opens the specified program on the top window at the maximum screen size for that program. The document or file name can also be specified. The program's module name and the full path for the document or file must be given, separated by one space character.

Other parameters can also be passed, such as command line switches, by including them after the document name.

The flag is set if the program is found.

Having run the program, Omnis has no way of determining whether it is running except by initiating a DDE conversation with it.

## Examples

```omnis
; The Start... commands takes the general form:
; Start program... {program documentPATH}

Test if file exists {C:\winword\winword}
If flag true
    Start program maximized {winword C:\winword\work\readme.txt}
End If
```