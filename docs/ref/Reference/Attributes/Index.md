# Index Attributes

## Notation

```omnis
[$root.$libs.LIBRARYNAME.$files.]FILENAME.$head.$indexes.INDEXNAME.Attribute
```

## Description

You can define as many indexes as you want in each file format. For each indexed field in a data file, Omnis maintains a table of Record Sequencing Numbers from which it can retrieve the indexed field in sorted order. This allows for very fast lookups to an Omnis data file.

The indexes for a particular file are stored in the `$indexes` group. To insert a new index, use `$add(fieldname,unique,upper case,indexed length)`.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | YES | Name of the index |
| `$desc` | YES | Description of the index |
| `$obj` | NO | Object containing the index (may be empty) |
| `$format` | NO | Format containing the index (may be empty) |
| `$unique` | YES | True for a unique index |
| `$simple` | NO | True for a simple index on only one field |
| `$uppercase` | YES | True for upper case only entry fields |
| `$fieldname` | YES | Field name of the object |
| `$parts` | NO | Group of index parts |