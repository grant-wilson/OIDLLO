# Error Handling

Once the application has been tested fully, most commands return an integer value where 0 indicates an error.

```omnis
NSF Set error field ('Error')

NSF Build view ('VIEW','LIST')

If flag false
    Ok message {Error [Error]} ;;Or call error routine to log it, etc
End if
```

## Creating and Deleting Notes

The `NSF Make note` command inserts a new note in the currently open file, sets its default form and then returns the `Note_ID` to you:

```omnis
NSF Make Note ('SimpleDataForm') with return value Note_ID

OK message {Made [Note_ID]}
```

Once you have the `Note_ID` for the note you want to update, the `NSF Add fields` command writes new field values to the note:

```omnis
NSF Add Fields (Note_ID,'Commit') with return value #F
```

Adding the fields deletes and replaces any fields that are already there. They set the flag and thus a text field bigger than 15K will not be added and will return an error.