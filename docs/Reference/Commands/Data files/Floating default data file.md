# Floating default data file

Sets the default data file as the current data file and changes dynamically whenever the current data file changes.

**Platform:** All

**Parameters:** File or list of files

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Floating default data file {file1[,file2]...}
```

## Description

The `Floating default data file` command is used in libraries which open more than one data file at once. It sets the default data file to be equal to the current data file and allows it to change (float) whenever the current data file changes.

The default behavior in Omnis is that as each new data file is opened, it becomes the "current" data file. The concept of a current data file is important when your commands refer to file formats without specifying a data file. For example, the command:

```omnis
Set main file {FCUSTOMERS}
```

This is ambiguous if more than one data file is open at the same time. To specify the data file to be used, you can use `Set default data file` to associate a file format with the current data file. For example, to associate `FCUSTOMERS` with `DATA1.DF1`:

```omnis
Set current data file {DATA1}
Set default data file {FCUSTOMERS}
```

References to `FCUSTOMERS` are now equivalent to references to `DATA1.FCUSTOMERS`. The association between `FCUSTOMERS` and `DATA1` remains in effect even if the current data file is set to a different data file. 

To return to the default state where the default data file "floats" to whatever the current data file is, use the `Floating default data file` command. This allows the specified list of files to dynamically track the current data file as it changes.

The command does not change the flag but is reversible. The previous default data files are restored when the procedure containing the command in a reversible block terminates.

## See also

`Set default data file` and `Set current data file`