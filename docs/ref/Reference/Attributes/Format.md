# Format

## Notation

```omnis
[$root.$libs.LIBRARYNAME.]$formats.FORMATNAME.Attribute
```

## Description

Format objects control the way Omnis stores, organizes, and presents your data. There are several kinds of Omnis format object: file, window, menu, report, search, or table. You can change these objects using notation; the change takes place in memory, and you must use the Save format or Revert format commands to save the format object to disk or revert to the last format object saved, respectively. You can use `$formats.$add(type,name)` to add a format object to the library.

The `$objs` and `$bobjs` groups contain objects contained within the format object: for example, fields for windows or search lines for searches. Use the notation `LIBRARYNAME.$formats.FORMATNAME.$objs.$makelist($ref.$name)` to list the objects in a particular format object.

## Attributes

A format object has the following attributes in addition to the attributes of a particular format type (a window format, for example). Not all these attributes apply to all kinds of format object. See the breakdown of object types in the attribute tree in the Omnis Developer's Guide.

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$name` | YES | name of the format |
| `$desc` | YES | description of the format |
| `$canassign` | NO | true if you can alter the object's value |
| `$ident` | NO | unique numeric identifier of the format within its group |
| `$formattype` | NO | type of the format: kFile, kWindow, kReport, kSearch, kMenu, or kTable (Omnis internal table such as color table) |
| `$moddate` | NO | last modification date for the format |
| `$createdate` | NO | creation date for the format |
| `$version` | YES | version information for the format |
| `$disksize` | NO | total disk size of the file (in bytes) |
| `$protected` | YES | true if the format is protected (not reversible) |
| `$external` | YES | true if the format is external |
| `$fvars` | NO | group of format variables |
| `$fvardefs` | NO | group of format variable definitions |
| `$datahead` | NO | data header objects for a file format |
| `$vals` | NO | group of field values for a file format |
| `$head` | NO | header objects for the format |
| `$objs` | NO | group of objects for the format |
| `$bobjs` | NO | group of background objects for a window format |
| `$procs` | NO | group of procedures for the format |
| `$formatdata` | YES | binary representation of the data for the format |
| `$toolgroup` | NO | a toolgroup object |