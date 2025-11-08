Cancel publisher

Platform: Mac only
Parameters:
Syntax:

Reversible:

NO

Flag affected:

YES

File or field list
Cancel publisher [{file|field1[,file|field2]...}]

This command cancels the publication of the fields specified. The field list can take a file name (for all
fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names
window. If no list is given, all publications for the library are canceled. There are no errors if the list
includes unpublished fields.

The flag is set if the command cancels the publication for one or more fields.
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Find first on CNAME
Publish now {CNAME,CTOTAL}
Cancel publisher {CNAME,CTOTAL}

