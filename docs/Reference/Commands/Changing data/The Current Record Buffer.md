# Changing Data Commands

The Changing data commands manipulate data held in Omnis data files only. Data is changed in the current record buffer.

**Platform:** All

## The Current Record Buffer

The current record buffer (or CRB) is stored in RAM and holds the "current" data. When a "main file" is selected and a window opened, the current record buffer reserves a space for the current record in the main file.

## Commands

### Prepare for edit
Prepares the current record for editing.

### Prepare for insert
Prepares a new record for insertion into the data file.

### Prepare for insert with current values
Prepares a new record for insertion, retaining the current values in the record buffer.

### Cancel prepare for update
Cancels the current prepare operation (edit or insert) and restores the record buffer to its previous state.

### Update files
Writes the current record buffer to the data file, committing any changes.

### Update files if flag set
Writes the current record buffer to the data file only if the flag is set.

### Delete with confirmation
Deletes the current record after requesting user confirmation.

### Delete
Deletes the current record without confirmation.

### Test for only one user
Tests whether the current user is the only user accessing the data file.

### Do not wait for semaphores
Sets the system to not wait for record locks (semaphores) when accessing data.

### Wait for semaphores
Sets the system to wait for record locks (semaphores) when accessing data.

### Do not flush data
Disables automatic flushing of data to disk.

### Flush data
Enables automatic flushing of data to disk.

### Flush data now
Immediately flushes all pending data to disk.