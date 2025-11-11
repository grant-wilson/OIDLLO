# Master Disk Creation

## Drive Selection

On Windows, the tool prompts for the drive name to use for your master disk(s). This dialog also contains a check box to redirect master making to hard disk. If it is checked, you do not enter a drive name.

## Disk Preparation Process

The Deployment tool now packs any files requiring it, then prompts you to insert the first disk. On the Macintosh, if the disk is unformatted, it will be formatted. The Deployment tool will check for the size of the disk and estimate how many disks are required. You must have enough disks formatted and labeled in the case of Windows.

> **Note:** On the Macintosh, if you have put a disk in the drive before the Deployment tool asks for the first disk, you must eject it (Cmd-E) then put it back in the drive.

## File Copying

The Deployment tool uses up as much space as it can on every disk by splitting files if necessary. When it completes the copying, the Deployment tool asks you to insert the first disk again so it can copy the finished `INSTALL.SCR` script onto it.

## Making Masters to Hard Disk

When you create the masters on a hard disk instead of floppy, instead of prompting for disks, the tool prompts you to create the destination directory or folder. The tool will tell you how much disk space you require and the free disk space of the different volumes you specify. Once you have created the destination, the Deployment tool copies all files to that folder.