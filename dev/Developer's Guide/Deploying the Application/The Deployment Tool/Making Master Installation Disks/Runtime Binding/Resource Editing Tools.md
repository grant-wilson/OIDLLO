# Resource Editing Tools

You can edit the Windows `OMNISRES.DLL` file resources using a resource editor capable of extracting dialogs, strings, and so on from a DLL file and replacing them after editing. Only the Microsoft App Studio has been found to work at the time of writing.

If you are customizing the installer, you need to temporarily rename the main executable file for the installer that you will be putting on the end-user's disk from `INSTALL7.BIN` to `INSTALL7.EXE` to allow the resource editor to work.

On the Macintosh you can modify resources using Apple's ResEdit program.

> **Warning:** If you are not familiar with these tools or with resources you should not attempt to change anything.

## Windows Resources

Windows resources of interest have the following resource numbers:

| Windows Object | Windows Resource Number | Description |
|----------------|------------------------|-------------|
| Preferences File Name (`.PRF`) | string 54 | |
| Initialization File Name (`.INI`) | string 55 | |
| Program File Name (`OMNIS.EXE`) | string 56 | |
| Extensions Directory Name | string 330 | |
| Startup Screen picture | bitmap 21 | This is currently a 256 color bitmap, and both Borland and Microsoft resource editors will refuse to edit it. The solution is to create another bitmap (16 color) and replace it. |
| Startup Screen Text (splash screen) | strings 650 to 657 | |
| Icons | icon 5 and on | This is the Omnis icon; you can change the following icons as well |
| Library files (`.LBR`) | string 440 | |
| Data files (`.DF1`) | string 441 | |
| Printer files (`.PRN`) | string 442 | |
| Ad-hoc Report files (`.AHR`) | string 445 | |
| DIF export files (`.DIF`) | string 446 | |
| SYLK export files (`.SYL`) | string 447 | |
| DBase export files (`.DBF`) | string 448 | |
| Lotus Work Sheet (`.WKS`) | string 449 | |
| Tab and comma delimited (`.TXT`) | string 450 | |
| Omnis Data Transfer (`.ODT`) | string 451 | |
| Preferences File Error Messages | strings 1110 and 1111 | |
| DLL temporary directory name | string 80 | |
| List of DLLs to be installed | string 200 and on | The list begins at string 200 and currently ends at string 204 which is empty, to mark the end of the list. Any DLLs appearing in this list will be copied to the DLLs temporary directory for version checking before being installed into Windows. |

## Macintosh Resources

On the Macintosh you can modify some resources using Apple's ResEdit program. In order to retain the changes you make to resources when updating your library to a new version of Omnis, keep a copy of the resources you modify in a separate resource file. You can then use ResEdit to replace the resources in the new runtimes you receive.

| Macintosh Object | Macintosh Resource Number | Description |
|------------------|---------------------------|-------------|
| Preferences File Name | `STR#1040-14` | There are two error messages `STR#2100-10` & `11` referring to this file. |
| Extensions Folder Name | `STR#1320-10` | |
| Startup Screen PICTs | resources 21 (color) and 22 (monochrome) | |
| Startup (splash) Screen Text | `STR#1640` strings 10 to 17 | |
| Omnis Icons File Name | `STR#4280` string 19 | Defaults to `OMNISPIC.DF1` |
| Startup Screen PICTs | `PICT 21` (color)<br>`PICT 22` (B&W) | |

### Customizing File Types and Icons

> **Note:** If you register your file types with Apple, it is possible to adapt Omnis to use a different set of icons from the default Blyth set. The Omnis resources `BNDL`, `FREF`, `ICN#`, `STR#1060` referred to below are in the runtime Omnis.

To customize file types and icons:

- Change `BNDL 128` Owner name from `O7$$` to your own Owner name
- Change `FREF 130` File Type from `O7$D` to your own data file type
- Change `FREF 129` File Type from `O7$A` to your own library file type
- Alter or Replace the icons in the `ICN#` resource
- Change the types and creator in the resource `STR# 1060` so Omnis will use them to load data files, and so on; `O7$$` is the creator, `O7$A` the library file type, and `O7$D` the data file type
- Change the runtime file's creator from `O7$$` to your own creator; the Integrator will use the finder information of the runtime when it creates the integrated application

### Omnis 7 Default Creator and File Types

| Type | Code |
|------|------|
| Omnis 7 Creator | `O7$$` |
| Omnis 7 File type | `APPL` |
| Library file type | `O7$A` |
| Datafile file type | `O7$D` |
| Ad-hoc reports file type | `O7$R` |
| Report Templates file type | `O7$T` |
| Omnis Preferences file type | `O7$P` |
| Extra Datafile segments file type | `O7$E` |
| Omnis Extensions file type | `O7$X` |
| Connects file type | `O7$Y` |

### Customizing Installer File Types and Icons

> **Note:** If you register your File types with Apple, it is possible to adapt the Installer to use a different set of icons from the default Blyth set. The Installer Resources `BNDL`, `FREF`, `ICN#`, `STR#1060` referred to below are in the runtime Omnis.

To customize installer file types and icons:

- Change `BNDL 128` Owner name from `O7$I` to your own Owner name
- Change `FREF 129` to `132` File Types to your own file types
- Alter or Replace the icons in the `ICN#` resource
- Change the types and creator in the resource `STR# 1060` so Omnis will use them to load data files and so on

### Installer Default Creator and File Types

| Type | Code |
|------|------|
| Installer creator | `O7$I` |
| Packed file type | `PACK` |
| Packed Split file type | `PKSP` |
| Split file type | `SPLT` |
| Script file types | `TEXT` |