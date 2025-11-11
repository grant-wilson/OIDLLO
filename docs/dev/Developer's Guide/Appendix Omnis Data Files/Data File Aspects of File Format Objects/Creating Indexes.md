# Data File Aspects of File Format Objects

The main part of this manual describes creating and modifying file formats. Some of the aspects of this apply only to file formats you use to structure Omnis data files.

## Creating Indexes

For each indexed field, Omnis maintains a table of record sequencing numbers from which it can retrieve the indexed field in sorted order.

Consider the following data:

| RSN | Code  | Name           | Description          |
|-----|-------|----------------|----------------------|
| 1   | C/100 | Diablo 630     | Daisy wheel printer  |
| 2   | B/100 | MACII          | Computer             |
| 3   | D/220 | Brother 1009   | Matrix printer       |
| 4   | A/100 | RGB Monitor    | Color monitor        |
| 5   | H/100 | Herc Monitor   | Monochrome monitor   |

The Record Sequence Number (RSN) is a unique number assigned to each record as it is inserted into the data file. If you index the fields for `CODE` and `NAME`, Omnis maintains two tables of RSNs.

### Index Keys

A key is the part of the field value used to sort the index. When you choose the indexed attribute for a character field, you can specify the number of characters (up to a maximum of seventy-five characters) to use in the key.

For example, a character field that can have up to 255 characters may have an index that uses only six characters in the key. The following field values are therefore indexed with the same "Corpor" key value:

- Corporate Housing Ltd.
- Corporate Sales Inc.
- Corporate Technology

Using an exact match find to locate one of these records is now impossible, and the search string "Corporate Sales Inc" will locate the "Corporate Housing Ltd" record if it was the first record of the three in the file.

### Unique Indexes

The unique index option prevents an index from having records with duplicate key values. When you execute the `Update files` command, Omnis checks for a unique key value. This means that in multi-user mode, the data file is locked and safe against simultaneous inserts with the same key value. If you make an attempt to insert a new key value in an index or change an existing key value, and the new key value already exists in the index, then the `Update files` command stops and returns an error code.

> **Note:** The error warning code (`#ERRCODE`) for an attempt to duplicate an index value is `KerrUnqindex`, and you can trap it with an error handler.

### Case-Insensitive Indexes

Case-insensitive indexes ignore the case of the characters in character and national data types. The key values for the following field values are the same:

- Hexadecimal
- HEXADECIMAL
- HeXaDeCiMaL