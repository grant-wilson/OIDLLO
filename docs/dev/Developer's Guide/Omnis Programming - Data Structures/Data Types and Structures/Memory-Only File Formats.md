# Merge List Command

The `Merge list` command copies certain lines from one list to another using the `Use search` option. The search `#LSEL=1` looks for the selected lines. The following example is a procedure that moves selected lines from list `#L2` to list `#L3`:

```omnis
Set current list #L3

Set search as calculation {#LSEL=1}

Merge list #L2 (Use search)

Set current list #L2

Delete selected lines

Redraw lists (All lists)
```

# Memory-Only File Formats

A file format is a kind of data structure itself, though for the most part you can't define variables of that type. Omnis provides two ways to use file formats as data structures in programming:

- Lists structured by the file format (see above section on lists)
- Memory-only file formats as global variables

If you use the **Set initial file mode** dialog, accessible through the **Modify** menu when a file format design window is active, you can define global variables visible from all open libraries. Each field in a memory-only file becomes a global variable in the CRB that you can access by name in the usual way. Memory-only files lose the field values when you close the library.

You may want to create a memory-only file with some date fields if your library is to manipulate dates, for instance. Once you set up the memory-only file, Omnis initializes its fields to empty or null. You can use the field values in calculations just like any other field. You might create some global date and time variables, for example, as Omnis provides none by default. You can use memory-only file formats to create "packages" of global variables accessible from all procedures.

To access a memory field in another open library file, use the dot notation (see below) to specify the library, file format, and field name:

```omnis
OK message {Field in other library is [Other_LBR.$Files.FILE1.FIELD1]}
```