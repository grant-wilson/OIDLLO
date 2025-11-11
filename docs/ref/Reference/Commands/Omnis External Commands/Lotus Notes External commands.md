# Lotus Notes External Commands

Lotus Notes is essentially a client/server package with data replication and RTF support. Its front end is a macro-driven GUI environment suitable for end-users and occasional programmers. With Notes you can share data with other LAN users and also, via the dial-in communications facility, with mobile users. As such, this package solves many of the data sharing problems larger companies have to deal with.

Omnis field names have to exactly match the Notes field names for Notes to return any information: use the `NSF Map fields` command to map Omnis fields to Notes fields.

The built-in mail system is essentially just another Notes database, in which messages are stored and forwarded to users of the system. The data file replication system takes care of many of the requirements of a mail system. Notes Mail implements a subset of the cc:Mail features but the Notes mail has flexibility and support for composite fields (or RTF) which is an enhancement on the cc:mail capability.

## The API

The Notes API is extensive and very well documented. It consists of a small DLL that must be available to the Omnis DLL. This initializes the Notes system which must be installed on the machine. To run the Notes external you must move the DLL into the EXTERNAL directory from the subdirectory UNUSED.

> **Note:** If you have the Notes2O7.DLL present in the external directory and you do not have Lotus Notes installed, you will get several messages to the effect that "File Error: Cannot find <xyz> DLL". If you do not want to access Notes move the DLL into the UNUSED subdirectory.

---

## NSF Set error field

Defines an error field which reports errors during procedure execution.

**Platform:** Windows

**Parameters:**
- Error field name
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Set error field (error-field-name) with return value status-field
```

This command defines an error field which reports errors during procedure execution. Once the error is reported to the error field execution continues. Most Notes commands return an integer value where 0 indicates an error.

**Examples:**

```omnis
NSF Set error field ('Error')
NSF Build view ('VIEW','LIST')
If flag false
    Ok message {Error [Error]} ;; or call error routine to log it
End if
```

---

## NSF Open file

Opens the database file with the specified pathname.

**Platform:** Windows

**Parameters:**
- Pathname
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Open file (path-name) with return value status-field
```

To determine the correct path for the file, open the file in Notes and use the Synopsis... option to read the path to that database. When the path is not specified `NSF Open file` will look in the Notes directory for the named file. A return value 1 indicates that the file was already open and was made the 'current' file, return value 2 indicates that the file was opened for the first time.

The number of simultaneous open databases is set to 8. The last opened database is the "current" one and reopening an open database simply makes it the "current" one. You must give the same path to the database file each time it is opened.

**Examples:**

```omnis
NSF Open file ('Names') with return value Statusfield
NSF Make Note ('SimpleDataForm') with return value Note_ID
If not(Note_ID)
    ; error
End if
; continue
```

---

## NSF Close all files

Closes all open Notes database files.

**Platform:** Windows

**Parameters:**
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Close all files with return value status-field
```

---

## NSF Close file

Closes the specified file and writes any data to disk.

**Platform:** Windows

**Parameters:**
- Pathname or Mail_File
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Close file (path-name|'mail_file') with return value status-field
```

A database remains open until it is closed with this command.

**Examples:**

```omnis
NSF Close file ('Mail_file')
```

---

## NSF Get info

Gets the file info for the current open Notes database file.

**Platform:** Windows

**Parameters:**
- Info string return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Get info with return value info-string
```

---

## NSF Who am I

Returns your user name for the current mail file.

**Platform:** Windows

**Parameters:**
- Info string return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Who am I with return value info-string
```

**Examples:**

```omnis
NSF Who am I with return value Username
```

---

## NSF Where's my mail?

Returns the server name where the current mail file resides.

**Platform:** Windows

**Parameters:**
- Info string return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Where's my mail? with return value info-string
```

**Examples:**

```omnis
Local format SERVERNAME (Character 10000000)
NSF Where's my mail? with return value SERVERNAME
```

---

## NSF Make server path

Returns the path to the specified server and NSF file.

**Platform:** Windows

**Parameters:**
- Server
- NSF file
- Path return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Make server path (server, nsf-file) with return value path
```

To access a database on a server and open a mail file, the user must have access to the server itself. Otherwise an error is returned when the API program attempts to open the database.

**Examples:**

```omnis
NSF Make server path ('LANSERVE','Specs') with return value NPATH
NSF Open Notes file (NPATH) with return value #F
If flag false
    Ok message {Error opening note file Specs}
End If
```

---

## NSF List open NSF files

Builds a list of open NSF files.

**Platform:** Windows

**Parameters:**
- List name
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF List open NSF files (list-name) with return value status-field
```

The list is built in the specified list for which a single column must have been defined.

---

## NSF Map fields

Maps Notes fields onto Omnis field names and field types.

**Platform:** Windows

**Parameters:**
- List name
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Map fields (list-name) with return value status-field
```

This command maps Notes fields onto Omnis field names and field types; you can map up to 32 fields. Once the map has been set up, an array of field references and the associated Omnis field types are held in RAM by the DLL interface and can be used with subsequent `NSF Select` and `NSF Build view` commands. The Omnis field names have to exactly match the Notes field names for Notes to return any information.

**Examples:**

```omnis
; set up variables for list
Set current list #L2
Define list {Note_ID,LastName,FirstName,PhoneNumber}
NSF Map fields ('#L2') with return value %%Return
NSF Build view ('People','#L2') with return value #1
Redraw windows (All windows)
```

---

## NSF Select

Uses the API call "NSFSearch" to carry out a sequential search of the current Notes database.

**Platform:** Windows

**Parameters:**
- Listname
- Select macro
- Date
- View title
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Select (list-name,select-macro,date,view-title) with return value status-field
```

This function scans all the notes in a database or files in a directory. Based on several search criteria, the function calls a user-supplied routine that fills the Omnis list for every note or file that matches the criteria. `NSFSearch` is a powerful function that provides the general search mechanism for tasks that process all or some of the documents in a database or all or some of the databases in a directory.

The date argument limits the search to notes created or modified since a certain time or date.

The view-title string contains the view name. If the selection formula specified by the second argument contains the `@ViewTitle` function, then Notes uses the view name specified by this argument to resolve this `@ViewTitle` function. If the selection formula does not contain the `@ViewTitle` function do not include the view-title parameter.

**Examples:**

```omnis
Set current list #L1
Define list (Store long data)
{PLAIN_TEXT,NUMBER,TIME_DATE,TEXT_LIST,RichStuff,Note_ID}
Clear list (All lists)
Set current list TEXT_LIST
Define list {#S3}
NSF Select ('#L1','@All') with return value %Found
For each line in list
    ; Process list
End for
Redraw windows (All windows)
```

---

## NSF Build view

Moves data from a view into an Omnis list.

**Platform:** Windows

**Parameters:**
- View name
- List name
- Text key (optional)
- Partial (optional)
- Number return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Build view (view-name,list-name[,text-key][,'Partial']) with return value number
```

This command moves data from a view into an Omnis list. You can also search the primary index with a text key, either using a partial or full match on the index. The search is insensitive to diacritical marks. The view-name and list-name parameters are compulsory. As each note is opened, its fields are read into the Omnis record buffer and then added to the list. Thus, the last Note found in the view is always loaded into the "mapped" variables. There is no way to prevent the values from being added to the list unless you were to redefine the columns of the list to be different to the "map".

**Examples:**

```omnis
Set current list #L2
Define list (Store long data) {Note_ID,LastName,FirstName,PhoneNumber}
NSF Map Fields ('#L2') with return value %%Return
NSF Build View ('People','#L2') with return value #1
Redraw windows (All windows)
```

`NSF Build view` does the following:

1. Opens the view note
2. Creates a collection of notes from the view
3. For each note, it uses its ID to open the view
4. For each field in the Omnis map it tries to read the named field from the note
5. If a matching field is found, it reads the value into Omnis
6. When all the "mapped" fields have been processed, it adds a line to the specified list

If you use a list with no mapped fields a blank line will be added for each note. The `NSF Build View` command returns the number of notes found in the view.

If you add the text-key parameter a search is carried out for a matching value in the primary index for that view. For example:

```omnis
NSF Build View ('People','#L2','Pon') with return value #1
```

The 'Partial' parameter will search for a partial match beginning with the text value supplied in parameter text-key. For example:

```omnis
;  Beginning with 'P'
NSF Build View ('People','#L2','P','Partial') with return value #1
```

---

## NSF Make Note

Inserts a new note in the currently open file, sets its default form and returns the Note_ID.

**Platform:** Windows

**Parameters:**
- Note ID return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Make Note with return value note-id
```

**Examples:**

```omnis
NSF Make Note ('SimpleDataForm') with return value Note_ID
OK message {Made [Note_ID]}
```

---

## NSF Copy Note

Copies a Note from the current database to a specified database.

**Platform:** Windows

**Parameters:**
- Path for destination
- Note ID return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Copy Note (path) with return value note-id
```

If the target database is not open, it will be opened, but not made current.

---

## NSF Mail Note

Sends a Note to the mail file.

**Platform:** Windows

**Parameters:**
- Note ID
- Note ID return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Mail Note (note-id) with return value note-id
```

The Notes DLL uses the API call `OSPathNetConstruct(NULL,szMailServerName,"MAIL.BOX", szMailBoxPath);` to create the path to the file. After writing to the Mail file, the data is not flushed to disk until the file is closed with `NSF Close file`.

---

## NSF Delete Note

Deletes the specified Note from the currently open file.

**Platform:** Windows

**Parameters:**
- Note ID
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Delete Note (note-id) with return value status-field
```

**Examples:**

```omnis
NSF Delete Note (Note_ID) with return value #F
If flag false
    OK message {Error}
End If
```

---

## NSF Write composite

Writes a composite field (or RTF) to a Notes field.

**Platform:** Windows

**Parameters:**
- Note ID
- Commit flag
- Field list
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Write composite (note-id,commit-flag,field1[,field2]...) with return value status-field
```

The current implementation limits the size of text fields written to Notes as the size limit on the Notes summary buffer of 15K. However, the `NSF Write composite` command can append text to an existing RTF field no matter how big it is and fields of any size can be read into Omnis.

When reading composite or RTF fields into Omnis, they are converted to plain text via the NSFItemConvert routines in the API. To append a text value to an existing RTF field you issue the following command:

**Examples:**

```omnis
NSF Write Composite (Note_ID,'Commit','RichStuff') with return value #F
```

This command never uses the 'map' table and always appends the text in the Omnis field to the composite field in Notes with the same name. The text is converted using the API convert to composite call, using the default fonts and styles. There is no control over the style of the composite field. There are no size constraints imposed by the Omnis interface, thus the Notes API calls to convert an RTF to text and the NSFSetText would be the only constraints when dealing with large fields.

---

## NSF Add fields

Writes new field values to the Note specified by the Note ID.

**Platform:** Windows

**Parameters:**
- Note ID
- Commit/NoCommit flag
- Field list
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Add fields (note-id,commit-flag,field1[,field2]...) with return value status-field
```

**Examples:**

```omnis
NSF Add fields (Note_ID,'Commit') with return value #F
```

In this form the `NSF Add fields` command does the following:

1. Opens the Note
2. For each field in the current 'map' table it adds a field to the Note
3. Writes the Note to disk
4. Returns the number of fields updated

The calls used to add the fields will delete and replace any fields that are already there.

You can specify a list of fields in which case the map table is ignored and the value of the field or fields is added, for example:

```omnis
NSF Add fields (Note_ID,'NoCommit','Field1','Field2' with return...
```

The Commit/NoCommit string controls the flushing of the note from the disk cache on the server.

---

## NSF Attach file

Attaches a file attachment to a Note.

**Platform:** Windows

**Parameters:**
- Note ID
- File path
- File name
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Attach file (note-id,file-path,file-name) with return value status-field
```

The file path and name are separate parameters, the file name being the name of the file as stored in the attachment and the path being the location of the file on the local hard disk.

---

## NSF Unpack file

Unpacks any files attached to the Note.

**Platform:** Windows

**Parameters:**
- Note ID
- File name
- File path
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Unpack file (note-id,file-name,file-path) with return value status-field
```

The file name and path are separate parameters, the file-name being the name of the file attachment and the file-path being the location of the file on the local hard disk.

---

## NSF Describe fields on form

Builds a list of objects on the specified form.

**Platform:** Windows

**Parameters:**
- Form name
- List name
- Field name
- Field type
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Describe fields on form (form-name,list-name,field-name,field-type) with return value status-field
```

Forms in Notes contain a certain amount of data relating to the fields and their data types. This command describes the field names and types of the form and places the description in the named list.

**Examples:**

```omnis
NSF Describe fields on form (MyForm,'FieldsList','Field','Type') with return value #F
```

---

## NSF Find forms

Builds a list of forms in the current Notes database.

**Platform:** Windows

**Parameters:**
- List name
- Field name
- Status return field

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
NSF Find forms (list-name,field) with return value status-field
```

Forms in Notes contain a certain amount of data relating to the fields and their data types. The following example builds a list of forms, stripping out any aliases in the names.

**Examples:**

```omnis
Set current list FormList
Clear list
NSF Find forms ('FormList','Form') with return value #F
For each line in list from 1 to #LN step 1
    If pos(';',lst(Form))
        Calculate FormList('Form',#L) as mid(lst(Form),1,pos(';',lst(Form))-1)
    End If
End For
```