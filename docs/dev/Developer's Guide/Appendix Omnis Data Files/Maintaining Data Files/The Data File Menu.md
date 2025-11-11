# Perform Repairs

Carries out the repairs automatically once the checks are complete. You should make a backup of the data file before choosing this option.

The check data log is similar to the trace log used in the debugger. When you launch Omnis, it clears the log. When you choose a Check data file operation, Omnis writes out all reports of damage and messages about any repairs carried out to the log. The Clear option results in a warning if there are any damaged areas reported in the log, and you should normally backup the data and carry out the repairs before using the data file. The Repair pushbutton is active when there are reports of damage in the log. Selecting Repair causes Omnis to repair all the damage listed in the log. Once begun, you cannot interrupt the process and a software crash or power failure can leave the data file in an unusable state: so backup before you start.

# The Data File Menu

When you select **Utilities >> Examine Data File**, Omnis installs the Data file menu.

## Check Free Blocks

Steps through the chain of free blocks and reports the number of free blocks. Any corruption causes Omnis to report an error.

## Change Data File Size

Displays the Change data file dialog, which lists the segments in the current data file. Only the first segment of the data file expands automatically as you add records. You must size the other segments with the appropriate Utilities selection.

You increase the size of a segment by clicking in the **Segment size** field and typing in a new number of 512-byte blocks.

You add a new segment with **Add segment**. This displays the Select directory for new segment dialog, which lets you choose a directory for the segment. On Windows, the allowed directories are the directory of the first segment and any directories in the `OMNIS` environment string, a list of directories similar to the DOS path. Omnis looks in all these directories for secondary data file segment files (DF2 and so on). On the Macintosh, you can put the new segment in the Omnis folder or in the root of any mounted volume.

You delete a segment other than the first one by selecting it in the list and clicking on **Delete segment**.

> **Note:** As the first data segment grows to accommodate additional data blocks, it can become fragmented: the sectors of the disk become non-contiguous because other files on the disk use sectors adjacent to the data file. This can cause slower disk access times because the read/write head must jump from one track to another to find records. This is particularly a problem in multi-user installations. The solutions are either to run a proprietary program to move all the data blocks onto contiguous sectors of the disk or to start with a recently formatted disk and create the data file at its maximum size before you delete any other files from the disk.

## Print File List

Prints a list of all the Omnis files stored in the data file, which is not always the same as the file formats in the library file because more than one library can open a data file.

## Toggle Unique Locks

Modifies the way in which multi-user locking is handled for that slot in the data file.

> **Note:** The default, non-unique locking, is faster but has the disadvantage that each time you lock a record, you lock approximately one in every 500 records in the same slot. This is the most reliable locking mode. If you find it essential to use row locking, where the locks apply to only one record at a time, you can toggle this mode on a slot-by-slot basis.

> **Information:** Information on the locking mode for each slot is given in the `UNIQUE_LOCKS` column of the statistics table. Use the horizontal scroll bar to scroll to the end of the table.

---

See the Omnis Reference for command equivalents for all these options.