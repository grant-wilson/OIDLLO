# Using Omnis Data Files

When using Omnis data files with the CMS, consider the following requirements:

## Cross-Platform Path Names

You must ensure cross-platform path names are correct.

When you install CMS resources into libraries, the dialog permits you to assign both a Macintosh and Windows path to the CMS database, which writes both paths into the library. The database dialog attempts to provide a default choice for the other platform's path for you, but you will need to supply the correct information.

## Multi-Platform User Maintenance

If you maintain users on multiple platforms, you need to:

- Find out what the name of the server volume will be when viewed from a remote machine
- Ensure that your Macintosh users always mount the necessary AppleShare volume, as the CMS will not automatically mount it

## Network Volume Naming Conventions

It is possible for the network volume to have a different name or drive letter for each Windows end user. Therefore, you must enforce a uniform and consistent naming convention or path to the network volume holding the CMS database.

## Database Location Failure Handling

One of the options when dealing with the failure to locate the CMS database is to let the end users try to find it themselves. Please include the name of the data file in the prompt you supply.

If the end user does look for the data file and successfully locates it, the CMS code within the remote library will remember it from then on.