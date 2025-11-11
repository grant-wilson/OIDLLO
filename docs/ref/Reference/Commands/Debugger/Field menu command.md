# Field menu command

The `Field menu command` performs field debugging and monitoring operations on specified fields or lists of fields. This command provides programmatic access to the Field menu options normally accessed by right-clicking (Windows) or Option-clicking (macOS) on a field name in the procedure editor.

**Platform:** All

**Parameters:** 
- Command option (see options below)
- List of file and/or field names

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Field menu command: option {file|field1[,file|field2]...}
```

## Options

The `option` parameter can be one of the following:

- Set break on field change
- Clear break on field change
- Set break on calculation
- Clear break on calculation
- Store min & max
- Do not store min & max
- Add to active fields list
- Remove from active fields list
- Send value to trace log
- Send minimum to trace log
- Send maximum to trace log
- Send all to trace log
- Open value window
- Open values list

## Field Name List Syntax

The list of field names can be entered in any of the following ways (including a mixture of file and field names):

```omnis
Fieldname1,Fieldname2,Fieldname3
```

```omnis
Fieldname1..Fieldname3
; includes all fields from Fieldname1 through Fieldname3 in file format definition order
```

```omnis
Fieldname4..
; includes Fieldname4 and all subsequent fields to the end of the format
```

```omnis
FileName
; includes all fields in the file format
```

```omnis
File1.Fieldname1,File5
; includes Fieldname1 from File1 and all fields in File5
```

## Option Descriptions

**Set break on field change** sets a field change breakpoint for each field in the list.

**Clear break on field change** clears any field change breakpoint for each field in the list. If no field names list is specified, all current field change breakpoints are cleared.

**Set break on calculation** sets a calculation breakpoint for each field in the list. The calculation for each field can be set with the `Set break calculation` command. Setting calculation breaks for more than a very few fields will cause procedures to run very slowly.

**Clear break on calculation** clears any calculation breakpoints for each field in the list. If no field names list is specified, all current calculation breakpoints are cleared.

**Store min & max** causes minimum and maximum values to be stored for each field in the list.

**Do not store min & max** clears "Store min and max" mode for each field in the list. If no field names list is specified, all current "Store min and max" settings are cleared.

**Add to active fields list** marks each field in the list as an active field.

**Remove from active fields list** marks each field in the list as not active. If no field names list is specified, all fields are marked as not active. Note that fields with breakpoints or with "Store min and max" mode set always appear on the active fields list.

**Send value to trace log** adds a line to the trace log for each field in the list. If no field names list is specified, all values for all fields on the active fields list are sent to the trace log.

**Send minimum to trace log** adds a line to the trace log for each field in the list for which "Store min and max" is set. If no field names list is specified, the minimum values for all fields for which "Store min and max" is set are sent to the trace log.

**Send maximum to trace log** adds a line to the trace log for each field in the list for which "Store min and max" is set. If no field names list is specified, the maximum values for all fields for which "Store min and max" is set are sent to the trace log.

**Send all to trace log** adds a value line to the trace log for each field in the list, and adds minimum and maximum lines to the trace log for each field in the list for which "Store min and max" is set. If no field names list is specified, this is carried out for all appropriate fields on the active fields list.

**Open value window** opens a value window for each field in the list, or for every field on the active fields list if no field names list is specified. There is a limit on the number of windows which can be open at once.

**Open values list** opens the values list for each of the field types given in the command's parameters. For example, `Field menu command: open values list {#1, Local1}` opens two values lists: one for Hash variables and one for Local variables. There is one values list for each file format, so if more than one field name in a particular file format is specified, the values list for that file will only be opened once. There is also a limit on the number of windows which can be open at once.

## See also

`Trace on`