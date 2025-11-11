# Clearing Format Variables

The **Clear format variables** command removes all the values from the current format from memory. The **Clear format variables when closed** command tells Omnis to remove values when it closes the current window or removes the current menu from the menu bar.

> **Note:** You can only refer to a format and its variables in an external library (that is, a library different from the one that defines your procedure) if you make the format external in that library.

You make a format external either with the command:

```omnis
Calculate $root.$libs.<library>.$formats.<format>.external as 1
```

or by finding the format and clicking the **External** button in the Library file dialog, which you can access through the **Utilities >> Library File Tools** menu item. See Library Tools for details.

# Local Variables

The **Local variable** command takes a variable name and a data type and creates a variable local to the procedure. Omnis creates the variable when you enter it and initializes it whenever you run the procedure. You can then refer to the variable within that procedure only.

You can create local variables which are lists, pictures and binary data types as well as all the data types except sequence. The **Field names** window displays all local variables in the active procedure.

```omnis
Local variable LLNUM (Number 0 dp)
```

You can create local variables without declaring them with the **Local variable** command: prefix the first reference to the variables with `%` (for numeric variables) or `%%` (for string variables). For example: