q Because Notes has a summary buffer size of 15,000 bytes, text fields can have only that many bytes.

RTF fields don’t have that limitation.

q You can't create fields with date range or number range data types.
q The list definition the map command uses can't exceed 512 characters
q You can have up to 32 mapped fields
q You can have up to 8 open data files
q The write to composite field command chooses default style for the text and this is hard-wired.
q The Lotus Notes API limits the number of items in a view that you can list to 32K.

Commands
You need to create fields or variables in Omnis with the same names as the Notes field names you want to
use and with compatible data types.

Command

Notes commands...

Parameters

Returns

NSF Set Error Field

Error field name

Pathname

Pathname or 'Mail_File'

NSF Open File

NSF Close all files

NSF Close File

NSF Get Info

NSF Who am I

NSF Where's my mail?

Status

Status

Status

Status

Information string

Information string

Information string

NSF Make server path

Server and NSF File

Path to server/file

NSF List Open NSF Files

List name

Status (number open??)

Command

NSF Map fields

NSF Select

NSF Build View

NSF Make Note

NSF Copy Note

NSF Mail note

NSF Delete Note

NSF Write RTF

NSF Add Fields

NSF Attach file

Parameters

List name

Listname, Select macro,
Date,View name

View name,List name[,Text
key][,'Partial']

None

Path for destination

Note_ID

Note ID

Returns

Status (number found/error)

Number of notes found

Note_ID

Note_ID

Note_ID (created)

Status

Note ID,Commit flag,Fields1...n

Status (fields updated)

Note ID,Commit flag,Fields1...n

Status (fields updated)

NoteID, Filepath, Filename

Status

Command

Parameters

NSF Unpack file

NoteID, File, Filepath

NSF Describe fields on form

Form name, List name, Field
name

NSF Find Forms

List name, Field

Returns

Status

Status

Status

