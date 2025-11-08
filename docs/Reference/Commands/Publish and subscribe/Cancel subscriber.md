Cancel subscriber

Platform: Mac only
Parameters:
Syntax:

Reversible:

NO

Flag affected:

YES

File or field list
Cancel subscriber [{file|field1[,file|field2]...}]

This command cancels the subscription of the fields specified. The field list can take a file name (for all
fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names
window. If no list of field names is given, all subscriptions for the library are canceled. There are no errors
if the list includes nonsubscribed fields.

The flag is set if the command cancels the subscription for one or more fields.
Subscribe field CNAME {Freds Mac: Public:Sales-Name}
Subscribe field CTOTAL {Freds Mac: Public:Sales-Total}
Enter data
Subscribe now {CNAME,CTOTAL}
Cancel subscriber {CNAME,CTOTAL}

