# Index Part

## Notation

```omnis
[$root.$libs.LIBRARYNAME.$files.]FILENAME.$head.$indexes.INDEXNAME.$parts.PARTNUMBER.Attribute
```

An index part attribute provides access to components of compound indexes. Compound indexes have index parts in the `$parts` group for a particular index.

## Management

You can add index parts with `$add(field name, upper case, indexed length)` and remove them with `$remove(field number or index part)`.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$obj` | NO | Object containing the object (may be empty) |
| `$format` | NO | Format containing the object (may be empty) |
| `$index` | NO | Index for the index part |
| `$fieldname` | YES | Field name of the object |
| `$fieldlength` | YES | Length of field indexed for the index part |
| `$uppercase` | YES | True for upper case only entry fields |

---

# Data File

## Notation

```omnis
[$root.$datas.]DATAFILE.Attribute
```

An open data file attribute provides access to Omnis data files and their properties.

## Overview

An Omnis data file stores the data, indexes, and data dictionary for an Omnis library. The `$datas` group contains all the currently open data files. The attributes `$clib`, `$dlib`, and `$libs` are duplicates here because a data file name can be specified before any file format name or field name.

To open a new data file, use the notation `$datas.$add(path,create,iname)`. This opens a data file at path with internal name iname. With create as `kTrue`, you create the file if it does not exist. A data file has all the standard attributes in addition to the ones below.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | YES | Name of the data file |
| `$clib` | NO | Current library |
| `$dlib` | NO | Design library |
| `$libs` | NO | Group of open library files |
| `$shared` | YES | True if the file is open in shared mode |
| `$pathname` | NO | Path name of the data file (first segment) on disk |
| `$disksize` | NO | Total disk size of the file (in bytes) |
| `$freesize` | NO | Estimated free bytes within the file |
| `$extrasize` | NO | Number of bytes of overhead in file for directory and similar structures |
| `$slots` | NO | Group of slots within the data file |
| `$segments` | NO | Group of segments for the data file |