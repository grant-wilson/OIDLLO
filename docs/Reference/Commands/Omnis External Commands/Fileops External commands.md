# FileOps External Commands

The FileOps external commands directly access the Windows (DOS) and Macintosh file systems and manipulate files and directories. With them you can:

- Use the standard Open... and Save As... dialogs to let the user choose a file or give the directory path and name of a new file
- Copy and move files, rename files, create and delete files, create directories or folders
- Open files, read and write text to and from files
- Set the type, size, date modified of a file

All the FileOps commands return a numeric result. `FileOpComm(...)` with return value `return-field` returns the operating System Result Error Code in `return-field`. The Omnis hash variable `#1` can be used to return the error code.

Almost all the PC FileOps commands will take wild-cards as arguments, where the Macintosh will not.

## Error Codes

### Error Codes Returned in Windows

- `1` - Too few parameters passed on the command line
- `12` - Out of memory error
- `-30` - Unable to delete directory or file
- `-36` - Disk IO error (or error during operation)
- `-43` - File not found
- `-48` - File or directory already exists
- `-51` - Bad file reference number
- `-59` - Problem during rename

### Error Codes Returned on the Macintosh

- `1` - Too few parameters passed on the command line
- `-33` - File or directory full
- `-34` - All Allocation blocks on the volume are full
- `-35` - Specified volume doesn't exist
- `-36` - Disk IO error
- `-37` - Bad file name or volume name (perhaps zero-length)
- `-38` - File not open
- `-39` - Logical end-of-file reached during read operation
- `-40` - Attempt to position before start of file
- `-42` - Too many files open
- `-43` - File not found
- `-44` - Volume is locked by a hardware setting
- `-45` - File is locked
- `-46` - Volume is locked by a software flag
- `-47` - One or more files are open
- `-48` - A file with the specified name already exists
- `-49` - Only one access path to a file can allow writing
- `-50` - No default volume
- `-51` - Bad file reference number
- `-53` - Volume not on-line
- `-54` - Read/write permission doesn't allow writing
- `-55` - Specified volume is already mounted and on-line
- `-56` - No such drive number
- `-57` - Volume lacks Macintosh-format directory
- `-58` - External file system error
- `-59` - Problem during rename
- `-60` - Master directory block is bad; must re-initialize volume
- `-61` - Read/write permission doesn't allow writing
- `-120` - Directory not found
- `-121` - Too many working directories open
- `-122` - Attempted to move into offspring
- `-123` - Attempt to do HFS operation on a non-HFS volume
- `-127` - Internal file system error

---

# GetFile

Prompts the user to open a file with the standard Open dialog. Returns the full pathname of the selected file or remains empty if no file is selected (Cancel button was clicked). The selected file is not opened.

**Platform:** All

**Parameters:**
- `path` - Path of file selected
- `dialog-title` - Dialog title (optional)
- `file-type` - File types (optional)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
GetFile (path[,dialog-title][,file-type]...) with return value return-field
```

You can enter the title of the dialog. The optional file types parameter limits the choice of file types available.

## File Types

**Windows file types:** Under Windows (DOS) files do not have type codes, but they do have extensions which serve the same purpose. You can specify one or more extensions (using wildcard patterns like those used in many DOS commands) separated by semicolons. For example, `"*.TXT"` would specify text files only.

**Macintosh file types:** On the Macintosh file types are four-character codes defined by convention (Omnis library files are type `"O7$A"`, for example). You can use ResEdit, DiskTop, or other such tools to discover file types. For example, `"TEXT"` would specify text files only.

## Examples

```omnis
; Windows
GetFile (PATH, 'Select a file', '*.TXT;*.DOC') with return value ERROR

; Mac
GetFile (PATH, 'Select a file', 'TEXT ttro') with return value ERROR
```

---

# PutFile

Prompts the user to enter a file name and path using the standard Save as... dialog. Returns the full pathname of the file the user entered or empty if no file was entered (Cancel button was clicked). The named file is not opened or created.

**Platform:** All

**Parameters:**
- `path` - Path of output file
- `dialog-title` - Dialog title (optional)
- `prompt` - Prompt (optional, ignored in Windows)
- `default` - Default filename (optional)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
PutFile (path[,dialog-title][,prompt][,default]) with return value return-field
```

You can enter the title of the dialog. The optional prompt is put above the name of the file the user enters. The default filename is displayed in the dialog.

The prompt parameter is ignored in the Windows version. If no default name is specified, the Macintosh uses "Untitled" and under Windows the field is left empty.

## Examples

```omnis
; Windows
PutFile (PATH, 'Save your file', 'MYFILE.TXT') with return value ERROR

; Mac
PutFile (PATH, 'Save your file', 'Save as','My file') with return value ERROR
```

---

# CreateFile

Creates the file specified in path. Returns any error code, or zero if none. Every directory or folder in path must already exist. `CreateFile` does not create directories or folders.

**Platform:** All

**Parameters:**
- `path` - Path of new file
- `file-type` - File type (optional, Mac only)
- `creator` - Creator (optional, Mac only)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
CreateFile (path[,file-type][,creator]) with return value return-field
```

The `file-type` and `creator` parameters apply to Macintosh only, and are ignored by all other versions. If `file-type` and `creator` are not specified, a TeachText text file is created with type `"TEXT"` and creator `"ttxt"`.

---

# MoveFile

Moves the file specified in `from-path` to the directory named in `to-path`. Returns any error code, or zero if none.

**Platform:** All

**Parameters:**
- `from-path` - From path (file to be moved)
- `to-path` - To path (the new location)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
MoveFile (from-path,to-path) with return value return-field
```

If `to-path` is a directory only, the file is moved to that directory. If `to-path` includes a filename and directory name the file is moved and renamed. This may fail if the `to-path` directory contains a file with the same name as `from-path` filename.

`MoveFile` cannot move a file across volumes (disks). Use `CopyFile` and `DeleteFile` instead.

The Windows version of `MoveFile` cannot move directories; the Macintosh version can.

---

# CopyFile

Makes a copy of the file specified in `from-path`. Returns any error code, or zero if none.

**Platform:** All

**Parameters:**
- `from-path` - From path (file to be copied)
- `to-path` - To path (of new file, optional)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
CopyFile (from-path[,to-path]) with return value return-field
```

The file name and path of the new file can be specified in `to-path`. The file named in `to-path` must not already exist. If `to-path` is not specified, a copy of the file named in `from-path` is created in the current directory using the same name with the extension `".BAK"` in Windows or followed by `" copy"` on the Macintosh.

---

# DeleteFile

Deletes the file specified in path. Returns any error code, or zero if none.

**Platform:** All

**Parameters:**
- `path` - Path of file to be deleted
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
DeleteFile (path) with return value return-field
```

On the Macintosh, files deleted with `DeleteFile` are not moved into the Trash. You cannot recover deleted files except with advanced disk utilities such as Norton Utilities.

---

# OpenFile

Opens the file named in path. Returns any error code, or zero if none. The file reference number is returned in `refnum` (in Windows, this is a DOS file-handle).

**Platform:** All

**Parameters:**
- `path` - Path of file to be opened
- `refnum` - Reference number or DOS file handle
- `'R'` - R parameter (optional, specifies read-only, otherwise read/write)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
OpenFile (path,refnum[,'R']) with return value return-field
```

This reference number is used to refer to the open file when calling `CloseFile`, `ReadFile`, and `WriteFile`. The R parameter is optional and is case-insensitive. When included this ensures the file opens as read-only, otherwise the file is opened as read/write.

---

# CloseFile

Closes the file referred to by the file reference number or DOS file handle specified in `refnum`. Returns any error code, or zero if none.

**Platform:** All

**Parameters:**
- `refnum` - Reference number or DOS file handle
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
CloseFile (refnum) with return value return-field
```

All open files are automatically closed when Omnis quits, but not when the current Omnis library is closed. Files should be closed correctly.

---

# ReadFile

Reads text from the file referred to by the file reference number or DOS file handle specified in `refnum`. Returns any error code, or zero if none. The characters read from the file are returned in `text`.

**Platform:** All

**Parameters:**
- `refnum` - Reference number or DOS file handle
- `text` - Text returned from file
- `start-position` - Start position (optional)
- `chars` - Number of characters (optional)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
ReadFile (refnum,text[,start-position][,chars]) with return value return-field
```

If `position` is specified, reading begins at that absolute character position (0 is the first character in the file), otherwise it begins at the current position (0 when the file is first opened). If `chars` is specified, only that many characters are read, otherwise the file is read until either the end of file is reached or 32,000 characters have been read, whichever occurs first.

---

# WriteFile

Writes text to the file referred to by the file reference number or DOS file handle specified in `refnum`. Returns any error code, or zero if none.

**Platform:** All

**Parameters:**
- `refnum` - Reference number or DOS file handle
- `text` - Text to be written
- `start-position` - Start position (optional)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
WriteFile (refnum,text[,start-position]) with return value return-field
```

If `position` is specified, writing begins at that absolute character position (0 is the first character in the file), otherwise it begins at the current position (0 when the file is first opened).

---

# CreateDirectory

Creates the directory or folder named in path. Returns any error code, or zero if none. The directory must not already exist.

**Platform:** All

**Parameters:**
- `path` - Path of new directory
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
CreateDirectory (path) with return value return-field
```

`CreateDirectory` does not create intervening directories. It only creates the last directory name in path.

---

# GetFileInfo

Returns information about the file specified in path. Returns any error code, or zero if none.

**Platform:** All

**Parameters:**
- `path` - Path
- `type` - File type (blank under Windows)
- `creator` - Creator (blank under Windows)
- `logical-size` - Logical size (number of bytes in file)
- `physical-size` - Physical size (number of bytes file occupies on disk; same as logical size under Windows)
- `creation-date` - Creation date (not stored under Windows)
- `creation-time` - Creation time (not stored under Windows)
- `modified-date` - Modified date
- `modified-time` - Modified time
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
GetFileInfo (path,type,creator,logical-size,physical-size,creation-date,creation-time,modified-date,modified-time) with return value return-field
```

A file may occupy more physical disk space than is necessary, because disk space is usually allocated in blocks of some fixed size. On the Macintosh, hard disk space is allocated usually in 512 byte chunks. This is why the logical and physical sizes can be different.

Windows (DOS) does not store the creation date and time. These are therefore the same as the modified date and time.

---

# SplitPathname

Splits a full pathname specified in path into the disk, directory and file-name components. Returns any error code, or zero if none.

**Platform:** All

**Parameters:**
- `path` - Path (to be split)
- `directory` - Directory component
- `file-name` - File name component
- `disk` - Disk drive letter (optional, only under Windows, from A to Z)
- `return-field` - Return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
SplitPathname (path,directory,file-name[,disk]) with return value return-field
```

For example, on the Macintosh the path `"my disk:folder:stuff"` is broken into `"my disk:folder:"` in `directory` and `"stuff"` in `file`. The `disk` parameter is only used under Windows, and it returns the disk drive letter.

---

# ChangeWorkingDirectory

Sets the current working directory.

**Platform:** All

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
ChangeWorkingDirectory (path) with return value return-field
```

---

# DoesFileExist

Checks whether a file exists at the specified path.

**Platform:** All

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
DoesFileExist (path) with return value return-field
```

---

# SetCreatorType

Sets the creator and type codes for a Macintosh file.

**Platform:** macOS

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
SetCreatorType (path,type,creator) with return value return-field
```