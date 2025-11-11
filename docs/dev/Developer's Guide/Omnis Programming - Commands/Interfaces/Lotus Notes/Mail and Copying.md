# Lotus Notes Integration

## Adding Fields with Parameters

You can specify a fieldname as a parameter, in which case Omnis ignores the mapping and adds the value of the field directly to that field:

```omnis
NSF Add fields (Note_ID,'NoCommit','Field1','Field2' with return...
```

The `"Commit"` or `"NoCommit"` string controls the flushing of the note from the disk cache on the server. Any string other than `"commit"` gives better performance but less data security in case of a server failure.

## Composite Fields (RTF)

When reading RTF fields, Omnis converts the RTF to plain text. To append a text value to an existing RTF field you can use the command:

```omnis
NSF Write Composite (Note_ID,'Commit','RichStuff') with return value #F
```

This command never uses the mapping and always appends the text in the Omnis field to the composite field in Notes with the same name. It converts the text using the default fonts and styles. There is no control over the style of the composite field.

## Mail and Copying

The Lotus Notes mail system is a standard Notes database with fields for items such as To, From, CopyTo, and so on. Notes placed in the user's file with the correct fields are forwarded by the Notes Mail Gateway.

You can insert a note directly into the mail and identify the mail server and the user's name:

```omnis
NSF Where's my mail? with return value ServerName

NSF Who am I? with return value MyName
```