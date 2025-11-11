# Import/Export with Connected Files

When records from an import file are inserted to a file that has parent files, the first indexed import field for each parent file is used as an auto find field so that, as each record is read in, the import field locates a matching record in the parent file before the file is updated.

## Rules for Exporting or Importing Connected Files

The following rules must be followed when exporting or importing data from database files that have connected files:

- When exporting data for a child file, at least one unique indexed field for each parent file must be included
- Data for the parent file is imported first
- When the child file is imported, a unique indexed parent file field is treated as an auto find field

An exact match find is immediately carried out using the contents of the field. Provided that the connected parent record exists, the connection is established. If the find fails, no connection is made to a parent record.

- Sequence fields can be exported but cannot be imported with the same values into sequence fields

It is unlikely that sequence numbers in a rebuilt data file will be the same as in the original file because some records in the original file might have been deleted. If you have used sequence fields as the only unique index, create a new numeric index field and import the sequence numbers into it. This new field can then be used to re-create the connections.

## Best Practices

The best way of tackling a complete export and import of a set of connected files is to draw a hierarchical block diagram of the connections. Start at the top by exporting unconnected records in Omnis data transfer format.