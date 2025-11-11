# Maintaining Data Files

The data file maintenance operations introduced in the last section are also available through the Data File Browser. Choose the **Design >> Data File Browser** menu item to display this window.

## Window Structure

The window has two panes:

### Data File Pane

Lists all open data files.

The data file pane has one row for each data file. The triangle or folder icon lets you display all the segments associated with the data file (see the last section). The data file line contains an icon for mode (single user or shared), the size of the file or segment, and the amount of free space.

### Slot Pane

Lists all the slots in the selected data file.

The slot pane lists the system slots (`#INDEXES` and `#SLOTS`) and the statistics for the slot. The Locks icon specifies unique or non-unique locks. See the section on the Examine Data File menu item in the last section.

## Data File Browser Toolbar

The Data File Browser has a toolbar with the following pushbuttons:

### Data File Operations

- **Open Data File** - Opens an existing data file, displaying it in the data file pane
- **Close Data File** - Closes the selected data file
- **Create Data File** - Creates a new data file containing just the system slots (`#INDEXES` and `#SLOTS`)
- **Set Current Data File** - Makes the selected data file the current data file, placing an asterisk in front of it
- **Check Data File** - Checks all the open data files, automatically repairing them as required (see Quick Check in the last section)

### Data File Mode

- **Single User** - Makes the data file single user
- **Shared** - Makes the data file shared

### Segment Operations

- **Add Segment** - Adds a segment to the data file (see last section)
- **Enlarge Segment** - Resizes the selected segment (see last section)
- **Delete Segment** - Deletes the last segment in a selected data file or the selected segment (see last section) if it contains no data and there is more than one segment in the data file

> ⚠️ **Warning**: This action is irreversible.

### Slot Operations

The window enables the following pushbuttons when you select a slot in the slot pane:

- **Rename Slot** - Lets you rename a slot, archiving it or making it match a renamed file format
- **Delete Slot** - Deletes an unused slot
- **Unique Locks** - Makes locks unique (see last section)
- **Non-Unique Locks** - Makes locks non-unique (see last section)