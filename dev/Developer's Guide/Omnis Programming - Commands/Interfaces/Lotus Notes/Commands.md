# Lotus Notes Integration Limitations

## Field and Data Type Limitations

- Because Notes has a summary buffer size of 15,000 bytes, text fields can have only that many bytes. RTF fields don't have that limitation.
- You can't create fields with date range or number range data types.

## Command and Mapping Limitations

- The list definition the `map` command uses can't exceed 512 characters
- You can have up to 32 mapped fields
- You can have up to 8 open data files
- The `write to composite field` command chooses default style for the text and this is hard-wired.

## View Limitations

- The Lotus Notes API limits the number of items in a view that you can list to 32K.

# Commands

You need to create fields or variables in Omnis with the same names as the Notes field names you want to use and with compatible data types.

## File and Session Commands

| Command | Parameters | Returns |
|---------|-----------|---------|
| `NSF Set Error Field` | Error field name | - |
| `NSF Open File` | Pathname or 'Mail_File' | Status |
| `NSF Close all files` | - | Status |
| `NSF Close File` | Pathname | Status |
| `NSF Get Info` | - | Information string |
| `NSF Who am I` | - | Information string |
| `NSF Where's my mail?` | - | Information string |
| `NSF Make server path` | Server and NSF File | Path to server/file |
| `NSF List Open NSF Files` | List name | Status (number open??) |

## Document and View Commands

| Command | Parameters | Returns |
|---------|-----------|---------|
| `NSF Map fields` | List name | Status (number found/error) |
| `NSF Select` | Listname, Select macro, Date, View name | Number of notes found |
| `NSF Build View` | View name, List name[, Text key][, 'Partial'] | - |
| `NSF Make Note` | None | Note_ID |
| `NSF Copy Note` | Path for destination | Note_ID |
| `NSF Mail note` | Note_ID | Note_ID (created) |
| `NSF Delete Note` | Note ID | Status |
| `NSF Write RTF` | Note ID, Commit flag, Fields1...n | Status (fields updated) |
| `NSF Add Fields` | Note ID, Commit flag, Fields1...n | Status (fields updated) |
| `NSF Attach file` | NoteID, Filepath, Filename | Status |

## Utility Commands

| Command | Parameters | Returns |
|---------|-----------|---------|
| `NSF Unpack file` | NoteID, File, Filepath | Status |
| `NSF Describe fields on form` | Form name, List name, Field name | Status |
| `NSF Find Forms` | List name, Field | Status |