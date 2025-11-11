Data File Aspects of File Format Objects

The main part of this manual describes creating and modifying file formats.  Some of the aspects of this
apply only to file formats you use to structure Omnis data files.

Creating Indexes

For each indexed field, Omnis maintains a table of record sequencing numbers from which it can retrieve
the indexed field in sorted order.

Consider the following data:

RSN
1
2
3
4
5

Code
C/100
B/100
D/220
A/100
H/100

Name
Diablo 630
MACII
Brother 1009
RGB Monitor
Herc Monitor

Description
Daisy wheel printer
Computer
Matrix printer
Color monitor
Monochrome monitor

The Record Sequence Number (RSN) is a unique number assigned to each record as it is inserted into the
data file.   If you index the fields for CODE and NAME, Omnis maintains two tables of RSNs.

A key is the part of the field value used to sort the index.  When you choose the indexed attribute for a
character field, you can specify the number of characters (up to a maximum of seventy-five characters) to
use in the key.

For example, a character field that can have up to 255 characters may have an index that uses only six
characters in the key.  The following field values are therefore indexed with the same “Corpor” key value:
q Corporate Housing Ltd.
q Corporate Sales Inc.
q Corporate Technology

Using an exact match find to locate one of these records is now impossible, and the search string “Corporate
Sales Inc” will locate the “Corporate Housing Ltd” record if it was the first record of the three in the file.

The unique index option prevents an index from having records with duplicate key values.  When you
execute the Update files command, Omnis checks for a unique key value.  This means that in multi-user
mode, the data file is locked and safe against simultaneous inserts with the same key value.  If you make an
attempt to insert a new key value in an index or change an existing key value, and the new key value
already exists in the index, then the Update files command stops and returns an error code.

(cid:112)(cid:32) The error warning code (#ERRCODE) for an attempt to duplicate an index value is

KerrUnqindex, and you can trap it with an error handler.

Case-insensitive indexes ignore the case of the characters in character and national data types.  The key
values for the following field values are the same:
q Hexadecimal
q HEXADECIMAL
q HeXaDeCiMaL

