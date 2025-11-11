# Create library

Creates and opens a new library file with a specified path name and optional internal name.

**Platform:** All

**Parameters:**
- `Do not close other libraries` â€” Optional flag to keep other libraries open
- `library-name` â€” Path and filename of the library to create
- `internal-name` â€” Optional alias to reference the library in procedures

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Create library [(Do not close other libraries)] {library-name[/internal-name]}
```

This command creates and opens a new library file. The path name of the file to be created and the internal name of the library when it is opened can be specified. The internal name is an alias that you supply and then use in your procedures to refer to that library file.

If no internal name is specified, the default internal name is the disk name of the file with the path name and suffix removed. For example, the internal name for `C:\MYFILES\TESTLIB.LBR` is `TESTLIB`. Similarly, the internal name for `hd:myfiles:testlib.lbr` on macOS is `testlib`.

A `Do not close other libraries` option can be specified so that you can open multiple libraries. If the disk file with the specified path name cannot be created (and opened), the flag is cleared and no libraries are closed. Otherwise, if the `Do not close other libraries` option is not specified, all other open libraries are closed (see the `Close library` command for the consequences of closing a library).

**Warning:** If the path name is the same as an existing library, the library that already exists is deleted and recreated. If the library was opened, it is closed and deleted; a new, empty library is then reopened.

## Examples

```omnis
Create library {C:\OMNIS\MYLIB.LBR/MyAlias}
; for Windows, or for Macintosh:
Create library {HD200:Omnis:MyLib/MyAlias}
Set design library {MyAlias}
```