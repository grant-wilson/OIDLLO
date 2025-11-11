# Internal Name

In Omnis, the "internal name" refers to an alias for a data file that can be specified when the file is opened. This identifier is used throughout various Omnis commands to reference open data files.

**Platform:** All

## Default Naming Convention

If no internal name is explicitly specified when opening a data file, Omnis automatically generates a default internal name by removing the path and file extension from the disk filename.

For example, on Macintosh the internal name for `hd:myfiles:testdata.df1` becomes `testdata`.

## Uniqueness Requirement

When an internal name is specified, Omnis validates that it is unique among all currently open data files. If a duplicate internal name is detected, a runtime error occurs.

## Lookup Files

Any Omnis data file can be opened as a lookup file. Once opened as a lookup file, the file formats within it can be used to look up field values based on an indexed search.

### Lookup File Structure

Each file format in a lookup file should consist of at least two fields:
- The first field serves as the index (usually a character field)
- The second and any subsequent fields can be any field type and hold the data to be looked up

### Performance Considerations

For data that does not require continual updating, it is recommended to move pictures, lookup data, and similar static content to a separate data file. This approach reduces backup time by allowing you to archive only the data that regularly changes.