# Revert format

This command reads the specified format from the library file on disk into RAM, discarding any changes made to that format using notation.

**Platform:** All

**Parameters:** Format name

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Revert format {format-name}
```

The command reloads the specified format from the library file on disk, reverting any runtime modifications made through notation. The flag is set if the format is successfully re-read. A runtime error occurs if the specified format cannot be found.

## Examples

```omnis
Calculate $windows.MYWIND.$objs.Field1.$visible as kfalse
; makes change to window
Open window MYWIND
Prepare for edit
Enter data
Update files if flag true
Revert format {MYWIND}
; puts window back to saved version
```