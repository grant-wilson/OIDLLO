# Set current data file

Sets the specified data file as the "current" data file.

**Platform:** All

**Parameters:** Internal name (of data file)

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Set current data file {internal-name}
```

When your procedures refer to file format names without specifying the data file, it is essential to make the appropriate data file current before setting a main file. This command designates which data file should be used as the default context for subsequent file operations.

**Examples:**

```omnis
Open data file {Archive/DataA}
Open data file (Do not close other data) {MYDATA/DataC}
Set current data file {DataA}
Set main file {File1}
; a notation like File1.Field1 now
; refers to DataA.File1.Field1
```

**See also:** Set default data file