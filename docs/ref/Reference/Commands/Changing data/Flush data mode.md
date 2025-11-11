# Data Modes

Omnis uses several data modes to control how data is handled in memory and written to disk. Understanding these modes is essential for managing data operations effectively, particularly when working with the Current Record Buffer (CRB) and data files.

## Prepare for Mode

"Prepare for..." mode is a general term which encompasses `Prepare for insert`, `Prepare for edit`, and `Prepare for insert with current values`. These modes apply only to direct Omnis data access and are not relevant to remote data access.

The Prepare for commands prepare Omnis for editing data by bringing data into the CRB. Prepare for update gets Omnis ready to insert or edit/insert records in the data file and any records in the connected files.

Without a Prepare for mode active, any calculations you make will never be committed to the Omnis data file. The `Update files` command writes the records in the CRB to disk and cancels the Prepare for mode.

## Flush Data Mode

Flush data is the default mode where any changed data is immediately written to disk after each `Update files` or `Delete` command.

The `Do not flush data` command causes all data file operations to be carried out without writing the changed data to disk at each `Update files` or `Delete` command.