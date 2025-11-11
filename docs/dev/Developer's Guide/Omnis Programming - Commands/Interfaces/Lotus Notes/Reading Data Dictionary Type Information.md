# NSF Copy Note Command

The `NSF Copy Note` command allows you to copy a note from the current database to a specified database. If the target database is not open, it will be opened, but not made current.

## NSF Mail Note

`NSF Mail note` copies a note to the mail file. After writing to the mail file, the data is not flushed to disk until the file is closed with the `NSF Close file ('Mail_file')` command.

**Note:** Once the Mail command is used for the first time, the database remains open until you close it.

# Reading Data Dictionary Type Information

Forms in Notes contain a certain amount of data relating to the fields and their data types. There are two commands, `NSF Find Forms` and `NSF List fields on form`, that you can use to read this information and create Omnis windows on the fly. This example builds a list of forms, stripping out any aliases in the names.