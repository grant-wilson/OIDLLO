# Multiple Omnis Runtimes under Windows

You may want to run two or more separate Omnis executables under Windows. You can structure separate applications to run in a single copy of Omnis using multiple libraries. Alternatively, you can bring up completely separate copies of Omnis and run the libraries in them. This second option lets you have two copies of the environment, global variables, and so on, and allows you to separate the executing libraries.

To do this, you must copy and rename the Omnis executable file and the code module within it:

- Make a copy of `OMNIS.EXE` (to `OMNISB.EXE` for instance)

**Note:** Running two copies of Omnis will require more memory.

# Preparing the MASTER Directory

In order to create the master disks, you need to set up the directories or folders in which to store the files. This directory or folder is the MASTER directory.

- Create a new directory/folder with an appropriate name such as `MASTER`

All the files you want to appear on your master must be in this directory. You can create further nested directories or folders within `MASTER` and can then place files within those. Each end-user installation creates these nested directories and the files within them just as you have them in the `MASTER` directory.

**Warning:** You must not put split files in `MASTER`.

On the Macintosh, arrange all your file and folder icons as they are to appear after a successful installation.

**Important:** You cannot have two files with identical names in the `MASTER` directory or within nested directories. The installer relies on unique file names to decide whether you need to insert a new disk during an installation. The installer includes the partial path to the file beginning at the `MASTER` directory level in the file name. You can create as many subdirectories within the `MASTER` directory as your installation requires or the operating system allows. Names of files within different subdirectories do not need to be unique as long as the nested directory names differ.

The Make Master process relies on specially named directories to tell the Deployment tool to do special things with certain files. The tool uses these directories only in the first stage of reading the directory tree; it then strips them out when creating the installation disks.

**Warning:** This could create a situation where two files are named identically (including the path). If you follow the rules for the different directories, you shouldn't have any problems.

All file names must be in UPPER case.

## Special Directory Names

### PACK.TMP

Contains a log file and all packed copies of the files that required packing. When you run Make Master again, it looks here to see whether to pack the file.

It doesn't repack unless you have modified the original file on a later date than the packed version. To force the Deployment tool to repack all the files, you can either delete the complete directory or delete the log file `TMP.LOG`.

### NOPACK

The Deployment tool does not pack files placed within this directory and places them on the first installation disk. You normally place your README files in this directory.

### SYS

The Deployment tool copies files and directories you place within this folder to the System Folder (Macintosh) or the `WINDOWS` folder (Windows) on installation.

### SER

This directory must contain only the Omnis runtime executable file. The installation serializes this file with the information the end user enters.

### CHK0, CHK1, CHK2, CHK3

The Deployment tool uses these directories to link files and directories (stored in the directory) to variables in the script.

**Important:** The Installer installs the files and directories if the user checks the corresponding check boxes on the installations options window. You turn these on by editing the `TEMPLATE.SCR` template script (see the next section).