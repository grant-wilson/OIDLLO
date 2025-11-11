Using Omnis Data Files
When using Omnis data files with the CMS,
q You must make sure cross-platform path names are correct

When you install CMS resources into libraries, the dialog permits you to assign both a Macintosh and
Windows path to the CMS database, the writes both paths into the library.  The database dialog tries to
provide a default choice for the other platform's path for you, but you will need to supply the correct
information.
q If you maintain users on multiple platforms, you need to find out what the name of the server volume
will be when viewed from a remote machine and make sure that your Macintosh users always mount
the necessary Appleshare volume, as the CMS will not automatically mount it

q It is possible for the network volume to have a different name or drive letter for each Windows end

user; thus you must enforce a uniform and consistent naming convention or path to the network volume
holding the CMS database

q One of the options when dealing with the failure to locate the CMS database is to let the end users try

to find it themselves; please include the name of the data file in the prompt you supply

q If the end user does look for the data file and does locate it, the CMS code within the remote library

will remember it from then on

