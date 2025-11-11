# Launch program

Launches a specified external Macintosh application program, optionally with a document file.

**Platform:** macOS

**Parameters:**
- `Do not quit Omnis` - Optional flag to keep Omnis running in the background
- `program-name` - Name of the program to launch (full pathname required)
- `document-name` - Optional document or file name (full pathname required)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Launch program [(Do not quit Omnis)] {program-name[/document-name]}
```

This command launches a specified external program which must be a Macintosh application. If a file name is included, then the program is launched with that file as a document. If the file name represents a document which the program being launched cannot understand, it will be ignored. Pathnames must be specified for both the program and document.

The default action is to quit Omnis, but this can be prevented with the `Do not quit Omnis` option. If this option is chosen and MultiFinder is running, Omnis will continue to run in the background, concurrently with the new program. A new program launched by Omnis will always be opened on top, even if Omnis is already in the background.

The flag is set to false if an error is detected, for example, if a program or file name cannot be found. Once a launch has been attempted, control passes from your application to the operating system and there is no automatic way of returning to Omnis.

## Examples

```omnis
Launch program {MacWrite II/SE30:Admin:Memo}
; Note full path for document or file name
If flag false
   OK message {Couldn't launch program}
End If
```