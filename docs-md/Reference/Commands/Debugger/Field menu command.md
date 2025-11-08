Field menu command

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Command option (see below)
List of file and/or field names

Syntax:

Field menu command: option {file|field1[,file|field2]...}

option can be one of the following:
Set break on field change
Clear break on field change
Set break on calculation
Clear break on calculation
Store min & max
Do not store min & max
Add to active fields list

Remove from active fields list
Send value to trace log
Send minimum to trace log
Send maximum to trace log
Send all to trace log
Open value window
Open values list

This command performs one of the Field menu options on the specified field or list of fields. The Field
menu is used to examine the value of fields and variables, for example. Normally, the Field menu is opened
by right button clicking (in Windows) or Option-clicking (on the Macintosh) on a field name in the
procedure editor. The list of field names is entered in any of the following ways (including a mixture of file
and field names):

Fieldname1,Fieldname2,Fieldname3
; or
Fieldname1..Fieldname3
; includes all the fields from Fieldname1 thru
; Fieldname3 in the file format definition order
Fieldname4..
; includes Fieldname4 and all the subsequent fields
; to the end of the format
FileName
; includes all the fields in the File format
File1.Fieldname1,File5
; includes Fieldname1 (from a file other than filename5)
; and all the fields in filename5.

You can select one of the options from the following list:

Set break on field change sets a field change breakpoint for each field in the list.

Clear break on field change clears any field change breakpoint for each field in the list. If no field names
list is specified, then all current field change breakpoints are cleared.

Set break on calculation sets a calculation breakpoint for each field in the list. The calculation for each field
can be set with the Set break calculation command. Setting calculation breaks for more than a very few
fields will cause procedures to run very slowly.

Clear break on calculation clears any field change breakpoints for each field in the list. If no field names
list is specified, all current calculation breakpoints are cleared.

Store min & max causes minimum and maximum values to be stored for each field in the list.

Do not store min & max clears "Store min and max" mode for each field on the list. If no field names list is
specified, then all current "Store min and max" are cleared.

Add to active fields list marks each field on the list as an active field.

Remove from active fields list marks each field on the list as not active. If no field names list is specified,
then all fields are marked as not active. Note that fields with breakpoints or with "Store min and max" mode
set always appear on the active fields list.

Send value to trace log adds a line to the trace log for each field on the list. If no field names list is
specified, all values for all fields on the active fields list are sent to the trace log.

Send minimum to trace log adds a line to the trace log for each field on the list for which "Store min and
max" is set. If no field names list is specified, then the minimum values for all fields for which "Store min
and max" is set are sent to the trace log.

Send maximum to trace log adds a line to the trace log for each field on the list for which "Store min and
max" is set. If no field names list is specified, then the maximum values for all fields for which "Store min
and max" is set are sent to the trace log.

Send all to trace log adds a value line to the trace log for each field on the list, and adds minimum and
maximum line(s) to the trace log for each field on the list for which "Store min and max" is set. If no field
names list is specified, this is carried out for all appropriate fields on the active fields list.

Open value window opens a value window for each field on the list, or for every field on the active fields list
if no field names list is specified. There is a limit on the number of windows which can be open at once.

Open values list opens the values list for each of the field types given in the command's parameters. For
example, Field menu command: open values list {#1, Local1} opens two values lists, one for Hash
variables, the other for Local variables. There is one values list for each File format, so if more than one
field name in a particular File format is specified, then the values list for that file will only be opened once.
There is also a limit on the number of windows which can be open at once.

See also Trace on.

