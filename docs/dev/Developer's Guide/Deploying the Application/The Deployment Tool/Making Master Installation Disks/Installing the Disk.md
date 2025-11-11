# Installing the Disk

## Installation from Floppies

When installing from floppies, the Installer will always search the current floppy for the next file to install. If it cannot find this file, the Installer will then prompt the user to insert the next disk.

## Installation from Hard Disk or Network

When installing from a hard disk or network, all files required by the install script are in a directory on the server or hard disk. When making masters for hard disk or network installations, you must check the **Make Masters to hard disk** checkbox.

## Mixed Installations

It is possible to mix installations. In order to do this, the installation must start from the hard disk or network. To force the Installer to prompt the user for a disk, you must remove the files to install from floppy from the installation directory on the hard disk or network drive.

This can be useful if you wish to customize an installation to each user where the customization only requires one or two files to be unique to each user and all others are the same. You can set up the general installation on a server and issue each user with his or her own special disk.