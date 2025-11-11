# Changed Field Lengths

Reorganizing the records for a file format in the data file creates a new file header block, clears the indexes and allocates all the complete blocks cleared to the free chain, converts the records to the new structure in place, transfers data to optimize it, removes the old file header, and constructs new indexes. Finally, Omnis recreates the data dictionary entry for the file format.

The **Reorganize and optimize** option (`Utilities >> Data File Tools >> Check Data File`) tries to optimize access time by writing records back onto new blocks of the data file and clears the old blocks that can then be re-used.

> **Warning**: Reorganization is not a data recovery option and should be carried out only on good data.

Reorganization can result in an increase in the size of the data file if you have added a new field, index, or connection, or if you have increased the size of an existing field, changed its type, or lengthened an existing index.

## The Utilities Menu

There are three options in the **Data File Tools** option on the Utilities menu.

### Examine Data File

Displays the Data file window that shows all the statistics for each slot in the current data file. It also installs the Data File menu (see below).

> **Note**: `#SLOTS` and `#INDEXES` are system slots.

The **Rename** pushbutton renames the selected slot and creates an archive of the data. You can also use this to rename the file format in the data file when you rename it in the library, which lets you continue to use the data file without needing to recreate the data. The **Delete** pushbutton deletes the selected slot.

### Reorganize Data File

Checks and reorganizes, if necessary, the data file for every file format in the library file.

> **Warning**: Do not attempt to start this option without adequate backup copies of the data file.

### Check Data File

Lets you selectively reorganize, reindex, or check the data file.

Unlike the **Reorganize Data** option, which applies to all formats in the library file, you can select individual file formats for reorganization. When you select this option, Omnis checks the data file against each file format and identifies the data file elements that need to be reorganized with an asterisk.

When you choose `Utilities >> Check Data File`, Omnis displays the Check data file dialog box with the various options for checking and reorganizing selected data file elements in a data file.

You can select one or more data file elements by holding down Ctrl/Cmnd-clicking on the required elements in the left-hand list. You select the operation to perform by clicking on the radio buttons in the **Operation** box:

#### Update Data Dictionary

Copies the data dictionary as stored in the current design library file format to the system slot held in the current data file.

If the slot for the file format requires reorganization, Omnis leaves unchanged the field types of the fields needing reorganization. If you make minor changes to a file format, such as altering field lengths and so on, Omnis uses the field lengths from the file format when determining the number of characters that you can type into the field. However, Omnis reads attributes that affect the way data is stored (such as field type) from the data dictionary.

> **Note**: When working with multiple libraries, there may be more than one file format with the same name. In this case Omnis uses read/write files in preference to memory-only, and will choose file formats held in the Design library in preference to standard libraries that are, in turn, chosen in preference to extension libraries.

#### Reorganize

Initiates a normal reorganization of the selected data file slots.

#### Reorganize and Optimize

Reorganizes the selected data file elements and attempts to store the records that optimize the access times; unused space distributes among the data and data files can get larger during this process.

#### Convert Pictures to Shared Format

Lets Omnis convert any pictures stored in the file to shared picture format.

#### Convert Old Type Data

Forces Omnis to convert Omnis 7 version 1.x slots into the version 2 and 3 format, which is more efficient and does not require reorganization when you add new fields.

#### Check Data

Used in conjunction with the check boxes and pushbuttons displayed to the right of the **Operation** box when you choose the option.

When you choose **Check data**, more options appear on the right side of the dialog:

##### Quick Check

This pushbutton opens a window called the Check data log that lists any damage in the data file.

> **Note**: This reflects only the damage found as the data file was used since the last time you repaired the data, and unless your library has "Nexted" through each record in all the files, this may not reflect the true state of the data. Omnis does not carry out any actual checking of the data file itself, and if Omnis finds no problems in the log, it displays the message "No damage found by quick check". The log has three options: Print, Clear, and Repair. Choosing the Clear option results in a warning if there are any damaged blocks reported in the log. The Repair option attempts to correct the damaged blocks and enters a report of found or lost data into the log window.

##### Check Data File Structure

Forces Omnis to examine the internal consistency of the areas shared by all slots, such as the free space; any problems are reported in the log and can be repaired by selecting the **Repair** option in the repair log window.

##### Check Records

Checks the data block structure and record validity for the selected slots.

##### Check Indexes

Checks the indexes for the selected slots; if repair is required, Omnis clears existing indexes and builds new indexes for the selected file slots.

> **Note**: Signs of a damaged index include: looping of records during report printing, missing records on a report, missing records in Find, Auto find, Next, or Previous operations.