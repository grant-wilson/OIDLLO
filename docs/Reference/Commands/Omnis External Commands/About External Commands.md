Omnis External Commands

This section describes the external commands supplied with Omnis. They are available for all platforms
except where indicated. All the external commands appear in the External Commands... group at the bottom
of the command list in the Omnis procedure editor.

About External Commands

You can extend the functionality of Omnis by adding your own external code modules. These can be
implemented as external commands or functions which get called from within Omnis. Under Windows,
they are written as Dynamic Link Libraries (DLLs) and on the Macintosh extensions are written as code
resources stored in a file. Extensions are placed in the EXTERNAL directory on DOS machines and in the
"Omnis Extensions" folder on the Macintosh. Any extensions found in this directory/folder will get loaded
automatically. Some of the extensions are placed in a subdirectory of the EXTERNAL directory/Omnis
Extensions folder and must be moved to the EXTERNAL directory/Omnis Extensions folder to appear in
the command list. See the Extending Omnis manual for further details.

The following external command packages are provided by Blyth Software: many other extensions are
available from third-party developers.

Extension name and description
QuickTime plays QuickTime movies directly in your Omnis
applications (Mac also requires PE extension)
CallXCMD accesses Hypercard XCMDs and XFCNs (Mac
only)
Help searches the available context-sensitive Help system
Generic give access to third party DLLs (Windows only)
FileOps access the Windows (DOS) and Macintosh file systems
manipulating files and directories
GetFiles lists files in a directory or folder
Replace exchanges one substring with another
MSMail gives access to MSMail from within your Omnis
library
Lotus Notes accesses any Lotus Notes database (Windows only)
Omnis Graphs retrieves and sets graphs attributes and objects

Windows DLL name Mac Extension name
qt.dll

QT & PE

n/a

xhelpcom.dll
generic.dll
fileops.dll

getfiles.dll
replace.dll
msmail.dll

notes2o7.dll
graphs.dll

CallXCMD

xHelpCom
n/a
FileOps

GetFiles
Replace
MSMail

n/a
Graphs

Omnis external commands are not reversible and cannot set the flag directly.

(cid:83)(cid:32) Many of the external commands described here can permanently alter or erase data on

your hard disk. For example, the FileOps commands give access to files that are not part of
Omnis. Please test your Omnis application carefully and be sure you understand how the
Windows (DOS) and Macintosh file systems work. Use these externals at your own risk.
Blyth Software cannot be responsible for information damaged or lost by using these
externals.

