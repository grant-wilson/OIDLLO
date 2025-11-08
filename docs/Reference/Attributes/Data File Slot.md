# Data File Slot

A data file slot attribute provides access to properties and metadata of individual slots within an Omnis data file. As Omnis writes data to disk, it creates a data file slot using the file format name. The slot name must match the file format nameâ€”if you rename one, you must rename the other.

## Syntax

```omnis
[$root.$datas.]DATAFILE.$slots.SLOTNAME.Attribute
```

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | NO | Name of the data file slot |
| `$issystem` | NO | True for a system slot |
| `$fieldcount` | NO | Number of fields in the slot |
| `$recordcount` | NO | Number of records in the slot |
| `$avreclen` | NO | Average record length |
| `$maxreclen` | NO | Maximum record length |
| `$disksize` | NO | Total disk size of the file (in bytes) |
| `$uniquelocks` | YES | True if the slot has unique locks |
| `$datadict` | NO | Data dictionary in binary form |

## Examples

```omnis
; Get the record count for a data file slot
Calculate lRecordCount as $root.$datas.myDataFile.$slots.mySlot.$recordcount

; Check if a slot is a system slot
If $root.$datas.myDataFile.$slots.mySlot.$issystem
   ; Handle system slot
End If

; Enable unique locks on a slot
Do $root.$datas.myDataFile.$slots.mySlot.$uniquelocks.$assign(kTrue)

; Get disk size information
Calculate lDiskSize as $root.$datas.myDataFile.$slots.mySlot.$disksize
```

## Notes

The `$slots` group contains the names of all slots within a data file. Most slot attributes are read-only, providing information about the slot's structure and contents. Only `$uniquelocks` can be modified to control locking behavior for the slot.