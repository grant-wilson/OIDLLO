# Miscellaneous CMS Issues

## Edit Library Information

You can review and edit the details of a library managed through the CMS with the Edit Library Information dialog. This dialog, accessed by clicking on the **Edit Library** pushbutton in the CMS toolbar, lets you change the following:

- Library Name
- Library ID
- Latest Version Number (current version number)
- Last Version Number
- Previous preferences for the library

## Delete Library

You can delete a selected library from the CMS database, but not from the remote sites, by clicking on the **Delete Library** pushbutton found above the library pane. This removes the library from the repository along with its revisions and objects.

**Warning:** This command is irreversible.

## Delete Object

You can remove selected objects from the CMS database by clicking on the **Delete Object** pushbutton found above the object name section of the objects pane. When the revision of a library deletes an object and the update process removes the object from its deployed libraries, you can clean up the repository by deleting the object from the CMS. Be sure that all users update their deployed libraries before deleting the object from the repository. Once you have deleted the object, the CMS will no longer recognize it as an object to delete from deployed libraries.

**Warning:** This command is irreversible.

## Change Notes

You can enter change notes, which the remote end user can read, for each individual object. First select the object in question and then click on the **Change Notes** pushbutton. The CMS displays the Format Change Notes dialog, which lets you edit the text in a scrollable pane.

When finished, click on **Save** to return to the Administration window or click on **Save and Next** to save the current Notes and move on to entering Notes for the next object.

## View Revisions

You can view the revisions for a given object by first selecting the object and then clicking on the **View Revisions** pushbutton. The subsequent dialog lets you view and modify change notes for a selected object, its update and mandatory flags, and all of its stored revisions.