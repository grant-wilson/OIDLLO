# Data File Segment

A segment represents one of up to fifteen separate physical files that comprise an Omnis data file. Each segment can be up to 256 megabytes in size and allows you to distribute a single logical data file across multiple physical files on disk.

## Syntax

```omnis
[$root.$datas.]DATAFILE.$segments.SEGMENTNAME.Attribute
```

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$pathname` | NO | Path name to the data segment on disk |
| `$disksize` | YES | Total disk size of the file (in bytes) |

## Remarks

Omnis data files can span multiple segments, each stored as a separate file on disk. Segments within the same data file must be named consecutively using the form `FILENAME.DFn`, where the extension ranges from `DF1` to `DFF`. Omnis treats these separate files as one continuous data file.

The `$segments` group contains the names of all segments for a data file. To add a new segment, use `$add(directory_name, size)` where size is the number of blocks.

## Examples

```omnis
; Build a list of segments in the data file
Calculate #L1 as MYDATA.$segments.$makelist($ref.$pathname,$ref.$disksize)
```