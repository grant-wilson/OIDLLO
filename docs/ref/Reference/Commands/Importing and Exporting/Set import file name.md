# Set import file name

This command specifies the name of the import file for subsequent import operations.

**Platform:** All

**Parameters:** 
- `import-file-name` - The name/path of the file to be used for importing data

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set import file name {import-file-name}
```

## Description

This command specifies the name of the import file. The flag is set if the import file is successfully selected. The current import file is used in any subsequent `Import field from file` commands.

If the command is used as part of a reversible command block, the import file is closed when the procedure terminates.

## Examples

```omnis
Set import file name {DATA.DB1}
Repeat
    Import field from file into #S1
Until #S1='start_data'
Call procedure m_importdata/20
Close import file
```

## See also

Prepare for import