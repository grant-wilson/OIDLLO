Set publisher options

Platform: Mac only
Parameters:

YES

Reversible:
¤ Publish on save
File or field list

Flag affected:

YES

Syntax:

Set publisher options [(Publish on save)] {file|field1[,file|field2]...}

This command sets up the conditions under which the editions for the published fields in the list are
updated. The Publish on save option causes the field values to be published when the current record buffer
values for the fields are changed. For list fields, the value is published on the #AFTER event.

Set publisher options alters the publisher options for all the published fields in the list. The field list can
take a file name (for all fields in a file) or a range of fields, which includes a range of fields in the order
listed in the Field names window. If no field list is given, the command operates on all published fields (in
the library).

The flag is set if the command alters the options for one or more fields successfully. The flag is cleared if
not running under System 7. If placed within a reversible block, the options are returned to their former
status when the procedure terminates.
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Set publish options (Publish on save) {CNAME,CTOTAL}
Prepare for edit
Enter data

Update files if flag set

