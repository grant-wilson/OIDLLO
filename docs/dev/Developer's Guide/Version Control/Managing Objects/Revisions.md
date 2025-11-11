# Check-In Modes

## Add New Revision

Add the object by incrementing the revision number by one.

**Note:** The VCS creates a new version, unlocks the format, and updates the check-in date and time and other status information.

## Add as New Format

Adds the object as a new object, setting version and revision to "1" (or another string you specify in the Check In Items dialog) and zero, respectively.

**Important:** You must set the mode to Add as new format the first time you check the object into the VCS.

## Afterwards Options

The Afterwards option lets you decide whether to keep the object checked out or whether to delete the local copy of the object using two check boxes. These choices are mutually exclusive, so checking one unchecks the other.

## Format Version

You can enter a new version in the Format Version field. Regardless of the check-in mode, the VCS sets the version to that number.

# Revisions

When you first check in an object, the VCS creates the object in its repository and sets the version to one and the revision to zero, as noted in the last section. Then each time you check in a new revision of the object, the VCS stores the changes and increments the revision. The sequence of changes to the object is the revision history of the object. Using the Revision History pushbutton on the VCS tool bar, you can see the revision history, print it, delete one or more revisions, or copy out a particular revision.

## Revision History Window

The Revision History window lists each revision with its revision number and the revision date. Selecting a revision displays:

- The user who modified the object
- The version string
- Labels for the revision in different libraries
- The object name
- The change notes (if any)

You can also set the external attribute of the object by checking the check box.

## Deleting Revisions

The Delete pushbuttons let you delete a revision if you have Read/Write privilege on the object.

Revisions record differences based on the current revision. That is, the current revision is complete in the repository. The previous revision stores the difference between the current revision and the previous. The one before that stores the difference between the previous and the next previous, and so on down to the initial revision, which stores nothing.

### Delete Old

The Delete Old pushbutton deletes the selected revision and all the revisions older than that revision. This means that you can now build only those revisions later than the one you deleted.

### Delete New

The Delete New pushbutton deletes the selected revision and all the revisions newer than that revision. You can now build only revisions prior to the one you deleted, and the one previous to that deleted revision becomes the current revision.

## Copying Out Revisions

You can also copy out a revision if you have Read/Write or Read Only privileges on the object.

- Select the object and click on the Copy Out as Read Only pushbutton