# Record Sequence Numbers

Omnis assigns the RSN just before saving the record in the data file, so it is not available for any calculations prior to the `Update files` command.

# Lists

The single most important (and really the only) structured data type in Omnis is the list. A list is a variable-length sequence of objects, each of which has the same structure. You can have lists of strings, lists of records, or lists of lists. The structure of each list element is a sequence of fields, so the list actually resembles a variable-length table of values.

## List Specifications

Each list can hold an unlimited number of lines and can have up to 400 columns. You can create lists using one of two formats: fixed-width or variable-width columns. The **Store long values** option in the `Define list` command creates the variable-width list, which allows you to build lists of pictures, lists, and character fields of up to 10,000,000 characters.

> **Note:** You can store lists in Omnis data files directly. To store a list in a SQL table on a server, you can map it to a binary field of some kind. See the Omnis Data Files appendix for details on storing lists through file formats.

## List Usage

Omnis makes use of lists in many different kinds of programming tasks. Lists are, for example, the basis for the list and table fields discussed in Chapter 3. You can use them to generate reports. You can use them to retrieve entire sets of data from the server. The list is truly the single most important data type to Omnis programming.