# Data File Segment

**Notation**

```omnis
[$root.$datas.]DATAFILE.$segments.SEGMENTNAME.Attribute
```

A segment represents a separate physical file within the current data file structure.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$pathname` | NO | Path name to the data segment on disk |
| `$disksize` | YES | Total disk size of the file (in bytes) |

## Description

An Omnis data file can consist of up to fifteen separate files called segments, each of which can be up to 256 megabytes. You must name different segments within the same data file consecutively using the form FILENAME.DFn, where the extension is in the range DF1 to DFF. Omnis treats these separate files as one continuous data file. 

To add a new segment, use `$add(directory name,size)` where size is the number of blocks. `$segments` is the group containing the names of all the segments for a data file.

## Examples

The following example builds a list of segments in the data file:

```omnis
Calculate #L1 as MYDATA.$segments.$makelist($ref.$pathname,$ref.$disksize)
```