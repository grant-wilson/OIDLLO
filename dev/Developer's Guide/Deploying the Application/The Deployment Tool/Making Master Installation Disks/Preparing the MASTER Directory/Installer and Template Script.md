# Installer and Template Script

## Installation Files

The `INSTALL` directory or folder nests under the `DEPLOY` directory where you have installed the Deployment tool. You will find several files in that directory. Copy these files to the `MASTER` directory.

| File | Description | Platform |
|------|-------------|----------|
| `INSTALL.EXE` | The installation program that copies files to the end user's hard disk | Windows and Macintosh |
| `INSTALL0.EXE` | A version of `INSTALL.EXE` with a plain icon instead of an Omnis icon | Windows and Macintosh |
| `TEMPLATE.SCR` | The deployment script that guides the installation; the Make Master process adds specific commands to this and renames it `INSTALL.SCR` on the master installation disks | Windows and Macintosh |
| `INSTALL7.BIN` | The installation program for Windows; `INSTALL.EXE` copies this to disk then renames it `INSTALL7.EXE` and runs it | Windows |
| `X7CLEAN.EXE` | The cleanup program for Windows; left in the `WINDOWS` directory for the end user to run to clean up the installation | Windows |

> **Warning:** Do not rename these files, or the Installer will not be able to complete the installation.

## Directory Structure Setup

### Runtime Files

If you supply runtimes that are already serialized upon installation, you should place the runtime in the root of `MASTER`, and ignore this step. Otherwise:

- Create a new directory inside `MASTER` and name it `SER`
- Place the Omnis runtime executable into `MASTER\SER`
- Place the `OMNISPIC.DF1` file into `MASTER`

### README and System Files

To install README and system files:

- Create two nested directories, `NOPACK` and `SYS`, under `MASTER`
- Place your README files inside the `NOPACK` directory
- Place all files and directories destined for the `WINDOWS` directory on DOS machines or the System Folder on the Macintosh inside `SYS`

> **Warning:** For Windows users: putting your own files within the `WINDOWS` directory is not normally good practice. They should be carefully named so they do not clash with other applications.

## Configuring Optional Installation Groups

The template script `TEMPLATE.SCR` contains three default check boxes (`CHK0`-`CHK3`). The `CHK0` check box is visible by default and corresponds to the set of files outside of the `CHK` directories; if the user checks this box, the Installer will install all the files not in `CHK` directories. By default, all other check boxes are invisible.

If you want to group files for partial installation, you can create up to three `CHK` directories (`CHK1`-`CHK3`) in the `MASTER` directory.

> **Warning:** You must not create `CHK` directories within other `CHK` directories. You may create subdirectories other than `CHKn` directories, however.

- Place the optional files and directories in the correct directories

### Editing the Template Script

Edit the template script `TEMPLATE.SCR` in a text editor. Find the `"SimpleInstall"` procedure:

```omnis
PROCEDURE("SimpleInstall")
```

Under this procedure there are six lines:

```omnis
;; AddCheckbox(chk1,"YOUR TEXT")
;; AddCheckbox(chk2,"YOUR TEXT")
;; AddCheckbox(chk3,"YOUR TEXT")
;; SetDlgItemValue(chk1,1)
;; SetDlgItemValue(chk1,1)
;; SetDlgItemValue(chk1,1)
```

Remove the two semicolons from the corresponding `AddCheckbox` and `SetDlgItemValue` lines to make a particular check box (`CHK1`-`CHK3`) appear in the Installer. Change the text `"YOUR TEXT"` to the text you want the Installer to display. For example, if you have a `CHK1` directory, uncomment the `chk1` lines above.

Next, find the `"SimpleUpdate"` procedure:

```omnis
PROCEDURE("SimpleUpdate")
```

Repeat the changes you made in `SimpleInstall`.

## Modifying the Tools Script

> **Note:** The Tools script (`TOOLS.SCR`) contains the commands for making the master. The supplied script instructs Make Master to leave 80K on the first, and 20K on any subsequent floppy disks. The extra amount on the first disk accommodates the completed Install script, which is not written until the end of the Make Master process, and on Macintosh to allow the system enough space to create a desktop file. If you find that the default safety space is not enough, you can modify the script. Follow the following steps.

- Open the `TOOLS.SCR` with a text editor
- Find the line which says `MakeMaster(80,20)` and change the values in the two parameters to the required number of kilobytes. The first value is for disk one, and the second for all subsequent disks
- Save the script in text format

## Preparing Floppy Disks

If you are making floppy-disk masters, you need to format and label the disks. On DOS machines, use the command `LABEL A:` to assign a name to each disk, or use the File Manager option **Label Disk...** from the Disk menu. Naming the disks correctly is important because the volume names of the disk are the prompts to the end user to insert the next disk during installation.

### Calculating Disk Requirements

To calculate the approximate number of disks you require:

1. Calculate the total size of all your files in the master directory
2. The packing routines reduce the size of your files by at least 30% (average 50%). Subtract this amount
3. Divide the remainder by the size of the disk, and you have an idea on how many disks you need to prepare

## Final Directory Structure

Your directories and folders should now look like this:

| Directory | Contents |
|-----------|----------|
| `MASTER` | Files* (see note below) to be installed in the user-selected directory/folder |
| `MASTER\SER` | Files* (see note below) that require serialization by the end-user |
| `MASTER\NOPACK` | Your ReadMe file(s) |
| `MASTER\SYS` | Files for the `WINDOWS` directory/System folder |
| `MASTER\FOLDER` | Any directories/folders other than those named above are created on the hard disk and will appear in `MASTER` |

> **Warning:** During making masters for DOS machines, the Deployment tool prompts for the drive to use and assumes the same drive for further disks. For Macintosh only, it will use the disk insertion event to pick the correct drive for the masters, so it is important not to insert a disk unless you are asked for it.

> **Note:** The hard disk space required to make masters will be approximately double the space already used by the files within your `MASTER` directory.