Fileops External commands

SetCreatorType
ChangeWorkingDirectory
DoesFileExist
GetFile
PutFile
CreateFile
MoveFile
CopyFile
DeleteFile
OpenFile
CloseFile
ReadFile
WriteFile
CreateDirectory
GetFileInfo
SplitPathname
The FileOps external commands directly access the Windows (DOS) and Macintosh file systems and
manipulate files and directories. With them you can

q Use the standard Open... and Save As... dialogs to let the user choose a file or give the directory path

and name of a new file;

q Copy and move files, rename files, create and delete files, create directories or folders;
q Open files, read and write text to and from files;
q Set the type, size, date modified of a file.

All the FileOps commands return a numeric result.
FileOpComm(...) with return value return-field

returns the operating System Result Error Code in return-field. The Omnis hash variable #1 can be used to
return the error code.

Error Codes returned in Windows

1
12
-30
-36
-43
-48
-51
-59

Too few parameters passed on the command line
Out of memory error
Unable to delete directory or file
Disk IO error (or error during operation)
File not found
File or directory already exists
Bad file reference number
Problem during rename

Error Codes returned on the Macintosh

1
-33
-34
-35
-36
-37
-38
-39
-40
-42
-43
-44
-45
-46
-47
-48
-49
-50
-51
-53
-54

Too few parameters passed on the command line
File or directory full
All Allocation blocks on the volume are full
Specified volume doesn't exist
Disk IO error
Bad file name or volume name (perhaps zero-length)
File not open
Logical end-of-file reached during read operation
Attempt to position before start of file
Too many files open
File not found
Volume is locked by a hardware setting
File is locked
Volume is locked by a software flag
One or more files are open
A file with the specified name already exists
Only one access path to a file can allow writing
No default volume
Bad file reference number
Volume not on-line
Read/write permission doesn't allow writing

-55
-56
-57
-58
-59
-60
-61
-120
-121
-122
-123
-127

Specified volume is already mounted and on-line
No such drive number
Volume lacks Macintosh-format directory
External file system error
Problem during rename
Master directory block is bad; must re-initialize volume
Read/write permission doesn't allow writing
Directory not found
Too many working directories open
Attempted to move into offspring
Attempt to do HFS operation on a non-HFS volume
Internal file system error

Almost all the PC FileOps commands will take wild-cards as arguments, where the Macintosh will not.

GetFile

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Path of file selected
Dialog title
File types
Return field

Syntax:

GetFile (path[,dialog-title][,file-type]...) with return value return-field

This command prompts the user to open a file with the specified file and path; it opens the standard Open
dialog. You can enter the title of the dialog. The optional file types parameter limits the choice of file types
available. It returns the full pathname of the file the user selects in path, or remains empty if no file is
selected (that is, the Cancel button was clicked). The selected file is not opened.

Windows file types

Under Windows (DOS) files do not have type codes, but they do have extensions which serve the same
purpose. You can specify one or more extensions (using wildcard patterns like those used in many DOS
commands) separated by semicolons. For example, "*.TXT" would specify text files only.

Macintosh file types

On the Macintosh file types are four-character codes defined by convention (Omnis library files are type
"O7$A", for example). You can use ResEdit, DiskTop, or other such tools to discover file types. For
example, "TEXT" would specify text files only.
; Windows
GetFile (PATH, 'Select a file', '*.TXT;*.DOC') with return value ERROR
; Mac
GetFile (PATH, 'Select a file', 'TEXT ttro') with return value ERROR

PutFile

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Path of output file
Dialog title
Prompt (ignored in Windows)
Default
Return field

Syntax:

PutFile (path[,dialog-title][,prompt][,default]) with return value return-field

This command prompts the user to enter a file name and path; it opens the standard Save as... dialog. You
can enter the title of the dialog. The optional prompt is put above the name of the file the user enters. The
default filename is displayed in the dialog. It returns the full pathname of the file the user entered in path,
or empty if no file was entered (that is, the Cancel button was clicked). The named file is not opened or
created.

The prompt parameter is ignored in the Windows version. If no default name is specified, the Macintosh
uses "Untitled" and under Windows the field is left empty.
; Windows
PutFile (PATH, 'Save your file', 'MYFILE.TXT') with return value ERROR
; Mac
PutFile (PATH, 'Save your file', 'Save as,'My file') with return value
ERROR

CreateFile

Platform:
Parameters:

All

Flag affected:

NO

Reversible:

NO

Path of new file
File type (Mac only)
Creator (Mac only)
Return field

Syntax:

CreateFile (path[,file-type][,creator]) with return value return-field

This command creates the file specified in path. It returns any error code, or zero if none. Every directory or
folder in path must already exist. CreateFile does not create directories or folders.

The file-type and creator parameters apply to Macintosh only, and are ignored by all other versions. If file-
type and creator are not specified, a TeachText text file is created with type "TEXT" and creator "ttxt".

MoveFile

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

From path (file to be moved)
To path (the new location)
Return field

Syntax:

MoveFile (from-path,to-path) with return value return-field

This command moves the file specified in from-path to the directory named in to-path. It returns any error
code, or zero if none. If to-path is a directory only, the file is moved to that directory. If to-path includes a
filename and directory name the file is moved and renamed. This may fail if the to-path directory contains a
file with the same name as from-path filename.

MoveFile cannot move a file across volumes (disks). Use CopyFile and DeleteFile instead.

The Windows version of MoveFile cannot move directories; the Macintosh version can.

CopyFile

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

From path (file to be copied)
To path (of new file)
Return field

Syntax:

CopyFile (from-path[,to-path]) with return value return-field

This command makes a copy of the file specified in from-path. It returns any error code, or zero if none.
The file name and path of the new file can be specified in to-path. The file named in to-path must not
already exist. If to-path is not specified, a copy of the file named in from-path is created in the current
directory using the same name with the extension ".BAK" in Windows or followed by " copy" on the
Macintosh.

DeleteFile

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Path of file to be deleted
Return field

Syntax:

DeleteFile (path) with return value return-field

This command deletes the file specified in path. It returns any error code, or zero if none. On the
Macintosh, files deleted with DeleteFile are not moved into the Trash. You cannot recover deleted files
except with advanced disk utilities such as Norton Utilities.

OpenFile

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Path of file to be opened
Reference number or DOS file handle
R parameter (specifies read-only, otherwise read/write)
Return field

Syntax:

OpenFile (path,refnum[,'R']) with return value return-field

This command opens the file named in path. It returns any error code, or zero if none. The file reference
number is returned in refnum (in Windows, this is a DOS file-handle). This reference number is used to
refer to the open file when calling CloseFile, ReadFile, and WriteFile. The R parameter is optional and is
case-insensitive. When included this ensures the file opens as read-only, otherwise the file is opened as
read/write.

CloseFile

Platform:
Parameters:

All

Reversible:

NO
Reference number or DOS file handle
Return field

Flag affected:

NO

Syntax:

CloseFile (refnum) with return value return-field

This command closes the file referred to by the file reference number or DOS file handle specified in
refnum. It returns any error code, or zero if none. All open files are automatically closed when Omnis quits,
but not when the current Omnis library is closed. Files should be closed correctly.

ReadFile

Platform:
Parameters:

All

Flag affected:

Reversible:

NO
Reference number or DOS file handle
Text returned from file
Start position
Number of characters
Return field

NO

Syntax:

ReadFile (refnum,text[,start-position][,chars]) with return value return-field

This command reads text from the file referred to by the file reference number or DOS file handle specified
in refnum. It returns any error code, or zero if none. If position is specified, reading begins at that absolute
character position (0 is the first character in the file), otherwise it begins at the current position (0 when the
file is first opened). If chars is specified, only that many characters are read, otherwise the file is read until
either the end of file is reached or 32,000 characters have been read, whichever occurs first. The characters
read from the file are returned in text.

WriteFile

Platform:
Parameters:

All

Flag affected:

Reversible:

NO
Reference number or DOS file handle
Text to be written
Start position
Return field

NO

Syntax:

WriteFile (refnum,text[,start-position]) with return value return-field

This command writes text to the file referred to by the file reference number or DOS file handle specified in
refnum. It returns any error code, or zero if none. If position is specified, writing begins at that absolute
character position (0 is the first character in the file), otherwise it begins at the current position (0 when the
file is first opened).

CreateDirectory

Platform:
Parameters:

All

Reversible:

NO
Path of new directory
Return-field

Flag affected:

NO

Syntax:

CreateDirectory (path) with return value return-field

This command creates the directory or folder named in path. It returns any error code, or zero if none. The
directory must not already exist. CreateDirectory does not create intervening directories. It only creates the
last directory name in path.

GetFileInfo

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Path
File type (blank under Windows)
Creator(blank under Windows)
Logical size (number of bytes in file)
Physical size (number of bytes file occupies on disk; same as logical size
under Windows)
Creation date (not stored under Windows)
Creation time (not stored under Windows)
Modified date
Modified time
Return field

Syntax:

GetFileInfo (path,type,creator,logical-size,physical-size,creation-date,creation-time,

modified-date,modified-time) with return value return-field

This command returns information about the file specified in path. It returns any error code, or zero if none.

A file may occupy more physical disk space than is necessary, because disk space is usually allocated in
blocks of some fixed size. On the Macintosh, hard disk space is allocated usually in 512 byte chunks. This is
why the logical and physical sizes can be different.

Windows (DOS) does not store the creation date and time. These are therefore the same as the modified
date and time.

SplitPathname

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Path (to be split)
Directory component
File name component
Disk drive letter (only under Windows, from A to Z)
Return field

Syntax:

SplitPathname (path,directory,file-name[,disk]) with return value return-field

This command splits a full pathname specified in path into the disk, directory and file-name components.
For example, on the Macintosh the path "my disk:folder:stuff" is broken into "my disk:folder:" in directory
and "stuff" in file. The disk parameter is only used under Windows, and it returns the disk drive letter.

