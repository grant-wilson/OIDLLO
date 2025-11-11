Resource Editing Tools

You can edit the Windows OMNISRES.DLL file resources using a resource editor capable of extracting
dialogs, strings, and so on from a DLL file and replacing them after editing.  Only the Microsoft App Studio
has been found to work at the time of writing.

If you are customizing the installer, you need to temporarily rename the main executable file for the
installer that you will be putting on the end-user's disk from INSTALL7.BIN to INSTALL7.EXE to allow
the resource editor to work.

On the Macintosh you can modify resources using Apple's ResEdit program.

(cid:83)(cid:32) If you are not familiar with these tools or with resources you should not attempt to change

anything.

Windows resources of interest have the following resource numbers:

Windows Object

Preferences File Name (.PRF)
Initialization File Name
(.INI)
Program File Name
(OMNIS.EXE)
Extensions Directory Name
Startup Screen picture

Windows Resource
Number
string 54
string 55

string 56

string 330
bitmap 21

Startup Screen Text (splash
screen)
Icons

strings 650 to 657

icon 5 and on

Library files (.LBR)

string 440

Description

This is currently a 256 color bitmap, and
both Borland and Microsoft resource
editors will refuse to edit it.  The solution
is to create another bitmap (16 color) and
replace it.

This is the Omnis icon; you can change
the following icons as well

Description

Windows Object

Data files (.DF1)
Printer files (.PRN)
Ad-hoc Report files (.AHR)
DIF export files (.DIF)
SYLK export files (.SYL)
DBase export files (.DBF)
Lotus Work Sheet (.WKS)
Tab and comma delimited
(.TXT)
Omnis Data Transfer (.ODT)
Preferences File Error
Messages

Windows Resource
Number
string 441
string 442
string 445
string 446
string 447
string 448
string 449
string 450

string 451
strings 1110 and 1111

Windows Object

DLL temporary directory
name

Windows Resource
Number
string 80

Description

List of DLLs to be installed

string 200 and on

The list begins at string 200 and
currently ends at string 204 which is
empty, to mark the end of the list. Any
DLLs appearing in this list will be copied
to the DLLs temporary directory for
version checking before being installed
into Windows.

On the Macintosh you can modify some resources using Apple's ResEdit program. In order to retain the
changes you make to resources when updating your library to a new version of Omnis, keep a copy of the
resources you modify in a separate resource file. You can then use ResEdit to replace the resources in the
new runtimes you receive.

Macintosh Object

Preferences File Name

Macintosh Resource
Number
STR#1040-14

Extensions Folder Name
Startup Screen PICTs

Startup (splash) Screen Text
Omnis Icons File Name
Startup Screen PICTs
Icons

STR#1320-10
resources 21 (color) and 22
(monochrome)
STR#1640 strings 10 to 17
STR#4280 string 19
PICT 21 (color)
PICT 22 (B&W)

Description

There are two error messages
STR#2100-10 & 11 referring to
this file.

Defaults to OMNISPIC.DF1

(cid:73)(cid:32) If you register your file types with Apple, it is possible to adapt Omnis to use a different set
of icons from the default Blyth set. The Omnis resources BNDL, FREF, ICN#, STR#1060
referred to below are in the runtime Omnis.

•  Change BNDL 128 Owner name from O7$$ to your own Owner name
•  Change FREF 130 File Type from O7$D to your own data file type
•  Change FREF 129 File Type from O7$A to your own library file type

•  Alter or Replace the icons in the ICN# resource
•  Change the types and creator in the resource STR# 1060 so Omnis will use them to load data files, and

so on; O7$$ is the creator, O7$A the library file type, and O7$D the data file type

•  Change the runtime file's creator from O7$$ to your own creator; the Integrator will use the finder

information of the runtime when it creates the integrated application.

EXE file default Creator and file types as follows:

Omnis 7 Creator
Omnis 7 File type
Library file type
Datafile file type
Ad-hoc reports file type
Report Templates file type
Omnis Preferences file type
Extra Datafile segments file type
Omnis Extensions file type
Connects file type

O7$$
APPL
O7$A
O7$D
O7$R
O7$T
O7$P
O7$E
O7$X
O7$Y
(cid:73)(cid:32) If you register your File types with Apple, it is possible to adapt the Installer to use a
different set of icons from the default Blyth set. The Installer Resources BNDL, FREF,
ICN#, STR#1060 referred to below are in the runtime Omnis.

n Change BNDL 128 Owner name from O7$I to your own Owner name
n Change FREF 129 to 132 File Types to your own file types
n Alter or Replace the icons in the ICN# resource
n Change the types and creator in the resource STR# 1060 so Omnis will use them to load data files and

so on

Installer default Creator and file types are as follows:

O7$I
PACK
PKSP
SPLT
TEXT

Installer creator
Packed file type
Packed Split file type
Split file type
Script file types

