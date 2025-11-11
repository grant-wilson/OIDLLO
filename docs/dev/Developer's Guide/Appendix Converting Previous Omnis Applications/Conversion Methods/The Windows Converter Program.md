# Conversion Warning

⚠️ All conversions will alter the original library file and are irreversible. Before starting any conversions you are advised to take a copy of the application and data files. Because of the way some paths are embedded within files you will need to work with the original files.

## Conversion Methods

The conversion process for early Omnis applications varies according to the version they were created with and, to a certain extent, their complexity.

### The Windows Converter Program

The Windows converter, `CONVERT.EXE`, is located in the subdirectory `CONVERT` under the main Omnis directory along with its associated help and text files. It converts Omnis Quartz and Omnis 3 libraries and data files into Omnis 7 version 1 files. You can then further convert these files into Omnis 7 files by loading them into Omnis.

Before the program will run correctly, it requires the Omnis 5 settings to be in the `WIN.INI` file. These are reproduced for you in the file `CONVERT.TXT` (found in the Convert directory), and you can cut and paste them from that file into your `WIN.INI` file if necessary.

ℹ️ If you have previously used Omnis 5 on your Windows system, your `WIN.INI` file should already contain these entries.