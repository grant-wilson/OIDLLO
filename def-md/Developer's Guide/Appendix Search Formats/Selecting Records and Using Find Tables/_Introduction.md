Selecting Records and Using Find Tables

A find table is a set of records that is defined when you use the Find, Find first, Find last, and Build list
from file commands.  The Find commands define a find table and also load the first record in the table into
the CRB.

A find table always has a record order and this can be defined by specifying an indexed field, as in:

Set main file {CONTACTS}

Find first on NAME

or by using one or more sort fields:

Set main file {CONTACTS}

Set sort field NAME

Find first

A search format or calculation can be specified in order to filter the records in the find table:

Set search name {S_LONDONERS}

Find first on NAME (Use search)

This loads the first record that passes the S_LONDONERS search criteria.

