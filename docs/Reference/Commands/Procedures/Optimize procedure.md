# Optimize procedure

This command stores an optimized form of the procedure so when the procedure is executed for the second time it runs much faster. The command is placed at the beginning of a procedure. Procedures which are executed frequently, such as control procedures and loops, are best optimized.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Optimize procedure
```

## Description

When `Optimize procedure` is executed for the first time, it converts the procedure being executed into its optimized form and continues execution. When the procedure terminates, the optimized form of that procedure is kept in RAM; the optimized form is executed if the procedure is called again.

If the `Optimize procedure` command is in a reversible block, the optimized form of the procedure is disposed of when the procedure terminates, so it will be rebuilt each time the procedure executes. The optimized procedure is also thrown away whenever the design window is open for the procedure or the procedure is modified using the notation.

> **Warning:** Optimizing too many procedures will increase the memory used which may eventually result in a slowdown or worse.

## Examples

```omnis
; Fast import via window
Optimize procedure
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
; tells Omnis to write data to disk immediately
Rebuild indexes
Flush data
; Changes mode back to 'Flush data'
```