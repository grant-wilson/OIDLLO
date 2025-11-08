âœ“ List directory . (19 files)

# Format

A format object controls the way Omnis stores, organizes, and presents your data. Format objects can be one of several types: file, window, menu, report, search, or table. You can modify these objects using notation; changes take place in memory and must be saved using the Save format command or reverted using the Revert format command. Use `$formats.$add(type,name)` to add a format object to the library.

The `$objs` and `$bobjs` groups contain objects within the format object, such as fields for windows or search lines for searches. Use the notation `LIBRARYNAME.$formats.FORMATNAME.$objs.$makelist($ref.$name)` to list the objects in a particular format object.

## Syntax

```omnis
[$root.$libs.LIBRARYNAME.]$formats.FORMATNAME.Attribute
```

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$name` | YES | Name of the format |
| `$desc` | YES | Description of the format |
| `$canassign` | NO | Returns true if you can alter the object's value |
| `$ident` | NO | Unique numeric identifier of the format within its group |
| `$formattype` | NO | Type of the format: `kFile`, `kWindow`, `kReport`, `kSearch`, `kMenu`, or `kTable` (Omnis internal table such as color table) |
| `$moddate` | NO | Last modification date for the format |
| `$createdate` | NO | Creation date for the format |
| `$version` | YES | Version information for the format |
| `$disksize` | NO | Total disk size of the file (in bytes) |
| `$protected` | YES | Returns true if the format is protected (not reversible) |
| `$external` | YES | Returns true if the format is external |
| `$fvars` | NO | Group of format variables |
| `$fvardefs` | NO | Group of format variable definitions |
| `$datahead` | NO | Data header objects for a file format |
| `$vals` | NO | Group of field values for a file format |
| `$head` | NO | Header objects for the format |
| `$objs` | NO | Group of objects for the format |
| `$bobjs` | NO | Group of background objects for a window format |
| `$procs` | NO | Group of procedures for the format |
| `$formatdata` | YES | Binary representation of the data for the format |
| `$toolgroup` | NO | A toolgroup object |

## Examples

```omnis
; List all objects in a window format
Do $formats.wMyWindow.$objs.$makelist($ref.$name) Returns lObjectList

; Get the format type
Calculate lFormatType as $formats.wMyWindow.$formattype

; Update the format description
Calculate $formats.wMyWindow.$desc.$assign('Updated window description')

; Check if format is protected
If $formats.wMyWindow.$protected
   OK message {This format is protected}
End If
```

## Remarks

Not all attributes apply to all kinds of format objects. See the breakdown of object types in the attribute tree in the Omnis Developer's Guide for specific details about which attributes are available for each format type.