# Data Types

## Binary

Binary data corresponds to binary large objects (blobs) on most database servers. See the DAM Data Type Mappings appendix.

## Reference

References contain internal codes ('tokens') for referenced objects in Omnis such as file format fields, objects in a window, or objects in a report. You can assign values to these objects using the `Set reference` command. References are extremely useful in dot notation expressions. This is discussed further below in the section on dot notation.

## Sequence

Every time Omnis inserts a new record into an Omnis data file, it assigns a unique number, the 32-bit Record Sequencing Number (RSN for short) to that record. There is a special data type, the sequence, for this type of data. Each RSN references a location in the data file. If you delete a record, Omnis does not reuse the RSN. The maximum value of the RSN is 4,228 million. The sequence type is not applicable to client/server data.

Omnis assigns Record Sequencing Numbers (RSNs) according to the following rules:

- The first record in a file has RSN 1, the second record RSN 2, and so on
- An RSN is never used again, even though the record may no longer exist

A sequence field provides a way for the user to see the RSN for any record in the Omnis data file, even though he cannot change it. You can also use a sequence field as a unique reference to any record in the data file.