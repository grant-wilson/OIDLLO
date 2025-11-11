# Set report name

Selects a report format for use with subsequent Print commands.

**Platform:** All

**Parameters:** Report name

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Set report name report-name
```

This command selects a report format for use with subsequent `Print...` commands. It terminates any report in progress and if used as part of a reversible command block, the previous name will be restored at the end of the procedure.

## Examples

```omnis
Set report name RLABEL
Set sort field CXTITLE (Upper case)
Print report
```

## See also

`Print record`, `Set sort field`, `Prepare for print`