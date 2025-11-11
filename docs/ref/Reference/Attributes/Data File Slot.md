# Data File Slot

**Notation**

```omnis
[$root.$datas.]DATAFILE.$slots.SLOTNAME.Attribute
```

## Description

As Omnis writes data to disk, it creates a data file slot in the data file using the file format name. The name of the data file slot must match the file format name. If you rename one you must rename the other. `$slots` is the group containing the names of all the slots within a data file.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | NO | Name of the data file slot |
| `$issystem` | NO | True for a system slot |
| `$fieldcount` | NO | Number of fields |
| `$recordcount` | NO | Number of records |
| `$avreclen` | NO | Average record length |
| `$maxreclen` | NO | Maximum record length |
| `$disksize` | NO | Total disk size of the file (in bytes) |
| `$uniquelocks` | YES | True if the slot has unique locks |
| `$datadict` | NO | Data dictionary in binary form |