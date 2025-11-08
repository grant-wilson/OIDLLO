Internal name
Many of the commands refer to the "internal" name of the data file. This is like an alias for the file and can
be specified when the data file is opened. If no internal name is specified, the default internal name becomes
the disk name of the file with the path name and suffix removed. For example, on the Macintosh the
internal name for "hd:myfiles:testdata.df1" is "testdata".

If the internal name is specified, a check is made to ensure the internal name is unique among the open data
files, and a runtime error occurs if this is not the case.

Lookup Files
Any Omnis data file can be opened as a lookup file. Once a lookup file has been opened, the file formats
within it can be used to look up field values based on an indexed search. Each file format should consist of
at least two fields. The first is the index (usually a character field), the second and any subsequent fields can
be any field type which hold the data to be looked up.

Provided that the data in the lookup does not require continual updating, it makes a lot of sense to move
pictures, lookup data, and so on, to a separate data file. This saves time making your backups by including
in the archive only the data that regularly changes.

