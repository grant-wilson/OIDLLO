# Start program normal

Starts another Windows application in a new window at its normal screen size.

**Platform:** Windows only

**Parameters:**
- Program name
- Document or file name (optional, full pathname for document or file)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Start program normal {program-name[ document-name]}
```

**Note:** If specifying `document-name`, add a space after `program-name`.

This command starts up another application in another window at its normal screen size. Omnis opens the specified program on the top window at the standard screen size for that program. The document or file name can also be specified. The program's module name and the full path for the document or file must be given, separated by one space character.

Other parameters can also be passed, such as command line switches, by including them after the document name.

The flag is set if the program is found. Having run the program, Omnis has no way of determining whether it is running except by initiating a DDE conversation with it.

## Examples

```omnis
; The Start... commands take the general form:
; Start program... {program documentPATH}
Test if file exists {C:\winword\winword}
If flag true
  Start program normal {winword C:\winword\work\readme.txt}
End If
```