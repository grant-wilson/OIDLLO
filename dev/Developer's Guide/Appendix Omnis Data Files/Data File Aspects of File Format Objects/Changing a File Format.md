# Changing File Mode

Changing the mode of an existing read/write file to closed is equivalent to closing the file. Omnis clears the CRB values for the file and releases the memory. If you reset the mode of the file back to read/write or read only, then Omnis reopens the file and sets up a record buffer in the CRB when the file is next needed.

> **Note:** If you edit a main file record whose parent file is closed, its connection to the parent record is not changed.

# Changing a File Format

Before you store any data in a data file, you can change the field definitions in the file format as much as you want. Just reselect a line and enter any changes in the entry boxes. Once you have created a data file, you must undertake changes to the file format with care.

> **Important:** Remember to reorganize the data file if you add an index or change a field type.

> **Warning:** Do not attempt to tidy up any blank lines in the format by moving fields into the gap because data is referenced by field number not by name.

The order in which the fields are entered does not matter, but Omnis uses the field numbers to identify the data. You should not attempt to change the field numbers at any stage, even before you store any data. If you do, the names of the fields in calculations change.