# Printing Reports Using Lists

Reports can take their data from lists as opposed to data files. The **Sort fields** dialog box includes a **Base report on a list** check box alternative to **main file**. When a list is selected for printing, all the data is read from corresponding fields in the list. The list can be sorted first, using the `Sort list` command, or the report's sort fields can be specified as usual.

The main advantage of lists over files for reports occurs when you print reports with child, parent and grandparent fields. The list can be built up with a procedure such as:

```omnis
Set current list #L1

Define list {Field1,...}

Set main file {Child}

Find first

Repeat

Load connected records {Parent}

Add line to list

Next

Until flag false
```