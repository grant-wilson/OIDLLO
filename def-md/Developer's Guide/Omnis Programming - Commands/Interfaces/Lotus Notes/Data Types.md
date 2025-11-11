Lotus Notes

Lotus Notes is a client server package that lets you share data with other users.  It contains a database
facility, email, and other facilities for sharing objects.  In particular, you can replicate data on different
notes servers, and Notes automatically keeps the replicated data synchronized.

You must have the Dynamic Link Library NOTES2O7.DLL in your EXTERNAL directory.  Omnis
supports Lotus Notes version 3.0 and later.

Data Types
The Notes data types map to specific Omnis types:

Notes

Omnis

Text
Date range
Number range
RTF
Text List
Date-time
Number
Note ID

Character  (15000)
Character
Character
Character
first column of a single char column list in Omnis
date time
Number
Number

There are some limitations on transferring data from Notes to Omnis:

