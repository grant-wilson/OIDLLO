# Close import file

Closes the current import file after data has been read.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Close import file
```

## Description

This command closes the current import file. It should be used once the data has been read in.

## Examples

```omnis
Set import file name {Data}
Prepare for import from file {Dif}
While flag true
    Prepare for insert
    Import data
    Update files if flag set
End While
Close import file
```