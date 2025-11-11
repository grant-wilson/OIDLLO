# Build externals list

This command builds a list of external routines and extensions available to Omnis Studio.

**Platform:** All

**Parameters:**
- `Clear list` (optional) - Clears the current list before building

**Reversible:** YES (when using the Clear list option)

**Flag affected:** YES

**Syntax:**
```omnis
Build externals list [(Clear list)]
```

## Description

On Windows, this command builds a list of externals found in the EXTERNAL directory. On macOS, it builds a list of extensions found in the Omnis Extensions folder.

The list created by this command has the following columns and field types:

| Column | Windows | macOS |
|--------|---------|-------|
| Column 1 | FileName (Char) | FileName (Char) |
| Column 2 | RoutineName (Char) | RoutineName (Char) |
| Column 3 | RoutineIndex (Number) | RoutineID (Number) |
| Column 4 | FileExtension (Char) | RoutineType (Char) |

When an external routine is called, the internal list of routines is always searched before the current resource path. If a full pathname for a file and a routine name is specified, only that path is searched.

The `Clear list` option clears the current list before building. The command becomes reversible when this option is used.

## Examples

The following example shows how you can build a list of externals:

```omnis
Format variable FLIST1 (List)
Set current list FLIST1
Define list (NAME,ROUTINE,IND,TYPE)
Build externals list
```