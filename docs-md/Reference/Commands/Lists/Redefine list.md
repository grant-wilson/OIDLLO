Redefine list

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

NO

List of file and/or field names

Redefine list {file|field1[,file|field2]...}

This command redefines the column headings of the current list. No change is made to the internal data
type and structure of the list; columns can neither be added nor removed, merely renamed. If you place more
field names in the Redefine list command than there were in the original list, the extra names are ignored.
Changing the field name of a column may cause a data conversion to take place as lines are added. List
fields on windows will no longer display the data in the list unless the calculation is altered to the new field
names.

The list of fields and/or files can be entered in the same form as the Define list command; see Define list.
The Store long values option is always left unchanged by this command.
Set current list #L1
Define list {Field1Date,Field2Num,Field3Char}
Add line to list
Redefine list {,,Field4Boolean}
; the third column is now defined Field4Boolean
Add line to list
; the Boolean field value is converted to a
; character field format 'YES' etc. and then

; added to the list

