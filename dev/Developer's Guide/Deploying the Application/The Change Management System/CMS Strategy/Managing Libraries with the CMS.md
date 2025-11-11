# CMS Update Options

Tells the library to skip the update without telling the user anything; this could result in libraries being out of synchronization and is not recommended.

## Skip the Update but Inform the End User

Skips the update but prints a message of your choice to the user, a safer choice.

## Let the End User Try to Locate the CMS Data File

Prompts the user to locate the database using a file selection dialog; this could allow the user to select an incompatible data file with unpredictable results, and you should take care to prevent this possibility.

> **Note:** When using a SQL database as the CMS repository, if the end user library cannot find the SQL server, there is no means of letting the end users manually find the server. See the later section on database issues for more details.

- Click on **OK** to finalize the database details

When you have set all the options, click on **Install** to incorporate the CMS resources into the library.

As a general rule, the earlier you load the CMS resources into a library the better. Ideally, you should install them immediately after creating the library. Libraries the CMS manages must allow for mixed-case and duplicate field names.

# Managing Libraries with the CMS

Once you have modified a library for use with the CMS, you must import it into the CMS and also distribute it in this initial form to the end users. Then, as you modify it outside the CMS using the usual Omnis tools, you must import it back into the CMS to update it appropriately.

## Importing a Library

- Click on the **Import library** pushbutton in the CMS tool bar

This loads the standard file selection dialog box, from which you choose the file. The CMS scans the library, loads its ID and Version into the library pane, and loads each of the objects (as it encounters them) into the object pane. Initially all the object options are set to their default values.

> **Warning:** If you are running the CMS from within the Workbench, take care to avoid loading a library that the Workbench already contains. This can cause a mismatch of names.

The CMS is not a library delivery system but rather an incremental updater of existing libraries. Thus it is more efficient to distribute the initial version of your library manually. It is recommended that you run the library immediately upon installation in order to verify the connections between the library and the CMS database.

When revising libraries it is important to bear in mind that you must not place any lines of code in front of the CMS startup code in the startup procedure of the library.

The CMS supports the use of the VCS; it specifically supports objects which have had the VCS change their `$ident` attributes.

## Reimporting a Library

After making changes to a library, you need to import the new version into the CMS once again.

- Click on the **Reimport** pushbutton found above the library pane

The CMS displays a standard library selection dialog from which you select the library to reimport in the usual fashion.

### Assign New Version Number

After you select the library, the CMS displays the **Assign New Version Number** dialog. The new version number you enter here should be higher than the current version number because the CMS uses this number to determine if the version you are importing is in fact older than the version in the database.

> **Note:** Previous versions of the CMS allowed only a single revision of a library, and you needed to be careful when administering the version numbers. It now allows unlimited revisions, but you must make sure the Last and Current Version numbers reflect the changes you wish to make and the revisions you want to install in the deployed libraries.

### Object Comparison Rules

Once you supply a valid number, the CMS imports each object from the revised library, compares it with the current version, and either updates an existing object or adds a new object. The decision process is complex and may at times prompt you for help. The rules governing the process are:

- If there is an existing object with the same name, `$ident`, and type, then perform a difference test. If there is a difference, store it as an update record.

- If there are no objects with the same name, `$ident` and type, add the object as new.

- If there is an object with the same `$ident` and type but a different name, the CMS prompts you to decide its update status.

- If there are no objects that have the same type, the CMS adds the object as new.

### When `$ident` Changes

The `$ident` can change if you:

- Duplicate an object in your library, throw away the old object, and rename the new object to the same name as the original; everything is the same except the `$ident`

- Build a new library from the VCS, with new objects, causing a new numbering order in the built library

### Finalization

After you import all the objects, the CMS marks any objects that were already in the database (and that the CMS did not either update or skip) as needing deletion from the client software.

The CMS marks all updated and deleted objects in the object pane as **Update** and **Mandatory** by default. It also assigns to each of them a revision record in which you can store end-user change notes. These records also contain changes to the update and mandatory flags.

The final stage of the reimport process displays the **Update Results** window, allowing you to review the proposed changes to the remote libraries.