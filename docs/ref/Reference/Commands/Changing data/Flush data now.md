# Flush data now

Causes any modified data which has not been written to disk to be immediately written to disk.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Flush data now
```

## Description

This command causes any modified data which has not been written to disk to be immediately written to disk. This command will only do something if a `Do not flush data` command has been executed.

This command leaves the flag unaffected and is not reversible.

## Examples

```omnis
; fast import via window
Test for only one user
If flag true
    Do not flush data
    Drop indexes
End If
Open window W_IMPORT
Prepare for import from file {dBase}
While flag true
    Prepare for insert
    Import data
    Update files if flag true
End While
Flush data now
; writes data immediately to disk
Rebuild indexes
Flush data
; changes mode to 'flush data'
```

## See also

Flush data, Do not flush data