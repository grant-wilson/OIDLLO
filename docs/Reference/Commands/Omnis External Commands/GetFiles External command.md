GetFiles External command

The Get files external package contains one command only. Get files is an external routine that lists all the
files of a specified type that are found in a directory or folder. The list of file names found are loaded into a
list.

Get files

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

List name
First column of list
Path name
File type
Creator type (Mac only)
Return field

Syntax:

Get files (list-name,first-column,path-name,file-type[,creator-type])

This command lists all the files of a specified type in a directory or folder. The list is specified by list-name
which must have at least one column defined in first-column. This column will hold the file name of the
files found, including the extension for DOS machines. The path-name parameter specifies the path to the
directory/folder where Omnis should look for the files and file-type selects the type of file to get. For file-
type you can use wildcards, *.LBR, for example. On the Macintosh you can select libraries using the file
type O7$A. Also on the Macintosh you can specify the creator-type, using O7$3 to select Omnis version 3
files, for example.

Under Windows, the parameters must be enclosed in quotes.

The following example uses the FileOps external command Split path name to split the pathname of all the
available libraries into the drive, pathname, and file name components. It sets up which types Get files
should select and builds the list of libraries in the directory/folder.

Local Variable lvPathName (Character 100)
Local Variable lvFileName (Character 32)
Local Variable lvDrive (Character 3)
Local Variable lvFileType (Character 10)
Local Variable lvCreatorType (Character 10)
Local Variable lvFileList (List)
Begin reversible block

Set current List lvFileList

End reversible block
Define list {lvFileName}
Calculate lvPathName as sys(10)
If sys(6)='W'

SplitPathname (lvPathName, lvDrive, lvPathName, lvFileName)

Else

SplitPathname (lvPathName, lvPathName, lvFileName)

End If
Calculate lvFileType as pick(sys(6)='W','O7$A','*.LBR')
If sys(6)='W'

Call external routine Get files/Get files
('lvFileList','lvFileName','lvPathName','lvFileType')

Else

Calculate lvCreatorType as 'O7$3'
Call external routine Get files
(lvFileList,lvFileName,lvPathName,lvFileType,lvCreatorType)

End If

