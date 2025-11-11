# Build List from Select Table

The `Build list from select table` command fetches all the rows of the select table into a list. You first need to define the list with the appropriate field-to-column mappings. Also, the command appends the values rather than overwriting any values in the list, so you may need to use the `Clear list` command to clear the list if you have used it before. You can also use this feature of `Build list from select table` to put multiple select tables into a list.

You can use `#LM` to limit the size of the list regardless of the number of rows in the select table. There are also commands provided by most servers to limit number of rows returned; do not confuse these with the `#LM` value, which just affects the list.

## Example: Basic Usage

The following procedure selects a table called Contacts with columns name and number directly into a list.

```omnis
Local variable LV_CONTACTS (list)

Set current list LV_CONTACTS

Define list { FCONTACTS }

Perform SQL { SELECT name, number FROM Contacts }

; Creates the select table of all rows and columns

If flag true

Build list from select table

End If
```

## Example: Using with Build Field Names List

You can use some of the general features of Omnis to generalize procedures. For example, you can't pass a file format into a procedure, but you can pass its name. To get a list of fields, you can use the name with square bracket notation to build a list with the `Build field names list` command. You can then use the list of fields in the `Map fields to host` command.

```omnis
Parameter FILENAME (Character)

Set current list #L1

Build field names list {[FILENAME]} (Clear list)

Map fields to host {^#L1}

Perform SQL {Select * From [FILENAME] }

; FILENAME must be the same as the table name

; Creates the select table of all rows and columns

If flag true

Set current list LDATA

Build list from select table

End If
```

## Performance Tip

You can generally improve performance in the `Build list from select table` command by setting the batch size with the `Set batch size` command. On a local area network, setting batch size to 35-40 is about right; on a wide area network, you will want a value of 255.