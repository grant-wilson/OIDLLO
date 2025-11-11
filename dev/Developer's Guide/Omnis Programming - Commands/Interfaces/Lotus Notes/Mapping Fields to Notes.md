# Working with Notes Data

You can have a variable or field with the name `Note_ID` to store the note IDs as you create and update notes. The `Note_ID` name is case insensitive.

The last opened database is the current database, and reopening an open database simply makes it current.

> **Important:** You must give the same path to the database NSF file each time.

## Mapping Fields to Notes

Even when returning only one value from Notes, it is usual to load the result into a list. Normally it is the developer who sets up Omnis variables with the same name as the fields in Notes. The Find Forms and List fields on form commands can automate this process.

Having set up the variables in Omnis, define a list with the columns required:

```omnis
Set current list #L2
Define list {Note_ID,LastName,FirstName,PhoneNumber,Type
NSF Map Fields ('#L2') with return value #F
Calculate Type as 'Person'
```

```omnis
Format variable Wtitle (Character)
Format variable LastName (Character)
Format variable FirstName (Character)
Format variable PhoneNumber (Character)
Format variable Type (Character)
```

You can also use a file format to set this up, as recommended in Chapter 6.

> **Important:** The Omnis field names must have the same names as the Lotus Notes field names, or you will not get any data back.

Once you've set up the mapping, you can use the `NSF Select` and `NSF Build view` commands. Some commands let you put individual data items into specific variables. This is slightly less efficient, since the server needs to remap its variables and query the types again. Any command that you run repeatedly in your code should use the `NSF Map` command to set up the field mapping.