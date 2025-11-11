Updating of Distributed Libraries
Every time you load a remote library, it starts the updating process.  The startup code in the startup
procedure locates the database and checks to see if an update is required.  If it is, then the library
automatically downloads the appropriate information or prompts the user to perform the update, depending
upon the code set up when the startup code was installed into the library.

Each object within the CMS  has an associated Update flag (Update, Don't Update, or Delete) that the
CMS sets according to the changes it detects when reimporting a managed library.  These flags govern the
action the remote library performs upon its own internal objects when updating itself.

There are various levels of remote user interaction with the update process.  The startup code lets the end
user indicate whether to update their library.  These flags are set in the OCMS Administration window
(see above).  The startup code also governs how the CMS treats library updates as a whole (set when you
install the CMS resources into the library).

You can change the settings of the startup code and then use the CMS to make the changes to the remote
libraries.  The Install CMS Resources dialog has an Import library after installing check box to make
this process easier.

The Action of the Startup Code in Detail

When loaded, the library runs the startup procedure first.  It looks for the CMS database, checks if a new
version is available, and reacts accordingly.  If it requires an update, the library displays a dialog box on the
screen.  If you have set up the code to make updates automatically, the only option available from here is
OK.

The alternative situation allows the user to
avoid the update by clicking on Cancel.  This
dialog also allows the user to choose whether to
prompt for every change and to show a
summary of change notes.

After the end user clicks OK, the startup code
queries all the objects belonging to the current
library in the CMS database.  It checks
whether there are changes or deletions,
performs the update, and displays the
Updating dialog describing each change with
change notes from the CMS.

After updating all the objects, the startup code displays a report of all the changes.  You can print this report
or click on Finished to clear it.

Finally, the startup code stores the current version numbers from the CMS in the updated library to
synchronize the library with the CMS database.  It then exits and returns control to the original
STARTUP/0 procedure in your library.

