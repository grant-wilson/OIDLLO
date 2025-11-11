# Maintaining Data Files

Reorganization is the process of converting the data file so that its structure reflects any changes that have been made to the file format(s) in the library file. If a reorganization or reindexing operation is unsuccessful, the data file may be left in a damaged state.

> **Warning:** You must ensure that you have adequate backups of the data file before attempting any kind of reorganization or reindexing of the data file.

## Reorganization

Reorganization is necessary if any of the following changes have been made to a file format:

- You have added or deleted indexes
- You have changed the field type of any field
- You have changed the file connections

Reorganization or reindexation is not necessary because of any of the following changes:

- New fields
- Changed field names