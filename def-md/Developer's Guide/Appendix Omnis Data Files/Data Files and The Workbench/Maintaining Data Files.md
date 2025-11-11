Maintaining Data Files

The data file maintenance operations the last section introduced are also available through the Data File
Browser.  Choosing the Design>>Data File Browser menu item displays this window.

The window has two panes:

q The data file pane

lists all open data files

The data file pane has one row for each data file.  The triangle or folder icon lets you display all the
segments associated with the data file (see the last section).  The data file line contains an icon for mode
(single user or shared), the size of the file or segment, and the amount of free space.

q The slot pane

lists all the slots in the selected data file

The slot pane lists the system slots (#INDEXES and #SLOTS) and the statistics for the slot.  The Locks icon
specifies unique or non-unique locks.  See the section on the Examine Data File menu item in the last
section.

The Data File Browser has a tool bar with the following pushbuttons:

q Open Data File

opens an existing data file, displaying it in the data file pane

q Close Data File

closes the selected data file

q Create Data File

creates a new data file containing just the system slots (#INDEXES and #SLOTS)

q Set Current Data File

makes the selected data file the current data file, placing an asterisk in front of it

q Check Data File

checks all the open data files, automatically repairing them as required (see Quick Check in the last
section)

q Single User

makes the data file single user

q Shared

makes the data file shared

q Add Segment

adds a segment to the data file (see last section)

q Enlarge Segment

resizes the selected segment (see last section)

q Delete Segment

deletes the last segment in a selected data file or  the selected segment (see last section) if it contains no
data and there is more than one segment in the data file

(cid:83)(cid:32) This action is irreversible.

The window enables the following pushbuttons when you select a slot in the slot pane:

q Rename Slot

lets you rename a slot, archiving it or making it match a renamed file format

q Delete Slot

deletes an unused slot

q Unique Locks

makes locks unique (see last section)

q Non-Unique Locks

makes locks non-unique (see last section)

