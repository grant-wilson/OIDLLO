# Build List from File

Generally, sorting of large numbers of records is time consuming and Omnis will try to use an index to avoid sorting if possible.

A typical use of the `Build list from file` command is to add all the child records that have the same parent record to a list. For example, to compile a list of child records (field `CF1`) that have the same value of a parent field `PF1`, the procedure is:

```omnis
; Locate parent record first and define the list
Set main file {Child}
Build list from file on PF1 (Exact match)
```

The `Exact match` option compares the parent field of each child record with the current parent in the CRB. Omnis uses the connection index to build the child list quickly.

## Using the Dot Notation with Data Files

### The Attribute Tree for Data Files

The Omnis attribute tree has several object types relating to data files, all subtypes of Standard: