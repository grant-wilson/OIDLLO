Putting Your Project under Version Control

The final step in setting up your project is to put your libraries under version control.  These libraries may
exist, or you may be creating them for the first time.  In either case, you develop the first version of your
library, then check the objects into the VCS.  Other users can then build local working versions of the
library using the Build Library VCS pushbutton.

When you have a library ready for checking into the VCS,
•  Bring the Format Browser to the front and open the library, then display all the objects by clicking on
the triangles or folders to the left of the object types, then select all the objects of each type by clicking
on the first one and dragging down to the bottom of the list

(cid:112)(cid:32) You don’t necessarily have to check in all the formats in the library, but it’s a good idea to
do so.  Otherwise, users will not be able to get to the objects in the library.  This could lead
to integration problems later.

(cid:83)(cid:32) You must check in the system tables for your library, and you must be very careful about
updating them.  When you change a component of a library table (a library variable, for
example, or a color) you must first check out the system table object, just as for any other
format.  If you don’t, when you build a library, Omnis will use the stored table, not the one
you’ve changed in your local library.  Also, you should never update from anything but a
complete library, since you can easily get the system tables into an inconsistent state.
Finally, you should not check in the #DEBUG format that sometimes appears; this exists
only temporarily for internal use.

(cid:112)(cid:32) It’s generally a good idea to put your library variables and other system-table-related

objects into a single format so you know when you need to check out the system table.
•  Click on the Check-In pushbutton, or click on any of the selected lines and drag and drop them all on

to the pushbutton

The Check In Items window that appears lets you set the check-in choices for each or all objects.  This
window lists all the objects you are checking in.

•  Click the Select All pushbutton to select all the objects in the list, then type “Initial check-in” or

something similar in the Notes field, then click the Add as new format radio button, then click the
Apply Details to Selection pushbutton, then click OK

(cid:73)(cid:32) The version string for each object is now “1”.  You can enter a special version in the

Format Version field if you want to use a different numbering scheme, though this is not
recommended

All formats in the VCS have both a version and a revision number, each of which is an integer value.  The
version indicates the major revision or release of an object and typically applies to all the formats in the
library (that is, it’s the version of the library); the revision number indicates a relatively minor change to
the object.  When you first check in an object, you can assign it a version; the VCS  automatically sets this
to 1 and the revision number to 0.  Each time you check in the format, you get a new revision, but the
version doesn’t change unless you change it explicitly.

A thermometer progress bar appears at the bottom of the screen showing the number of objects you have
added so far.  First, the VCS checks for the library in the database; in this case, it isn’t there, so the VCS
displays a dialog to ask whether to add the new library.
(cid:73)(cid:32) This dialog appears because of a preference setting. To bypass this prompt, set your User

Preferences for Check In to Skip that item and go on.

•  Click the Add New Library pushbutton

The system creates a database record for this library and adds all the selected objects to it, showing you
progress on the thermometer bar.

If preferences
prompt for refresh,
a window appears
asking whether you
want to refresh the
VCS window.
•  Click Yes,

then click on
the VCS
window to
bring it to the front

•  Click the triangle or folder to the left of the library name to display its formats

