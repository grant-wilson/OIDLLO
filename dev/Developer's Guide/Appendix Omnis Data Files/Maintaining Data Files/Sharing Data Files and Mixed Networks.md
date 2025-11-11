# Sharing Data Files and Mixed Networks

## File Sharing Capabilities

All Macintosh and networked volumes are sharable, but DOS files are sharable only if you run the `SHARE` command. Omnis opens data files in shared mode by default, and there is no need to choose any special options. 

If you open a library or data file on a non-sharable volume, Omnis opens the files in exclusive mode and the operating system prevents the files from being opened more than once.

## Operations Requiring Exclusive Access

Some data file operations require that only one user is using the data file:

- Check free blocks
- Reorganize
- Reindexing
- Repairing data
- Deleting or renaming a slot

## Cross-Platform Data File Sharing

You can share data files between all platforms without change as long as you are using Omnis 7 version 2 and above. 

### File Naming Conventions

You should choose file names for shared data files with Windows in mind: a maximum of eight characters plus a three character extension, such as `.DF1`, `.DF2`, `.DF0`, `.DFB`, `.DFC`, `.DFD`, `.DFE`, and `.DFF`.

## Platform-Specific File Identifiers

Data and libraries created in Windows will not have the correct Omnis 7 Creator (`O7$$`) and Type (`O7$D`, `O7$A`) on the Macintosh. These are file identifiers used by the Macintosh operating system to label each file and to connect the Omnis program to the file so that when you double-click on the file, you launch Omnis. 

Windows uses the file extension to launch the appropriate program. When you install Omnis, you can click on the `.DF1` and `.DF2` files to launch Omnis.