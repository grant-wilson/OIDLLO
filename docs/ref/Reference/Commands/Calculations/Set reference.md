# Set reference

Sets up and stores a reference to an item in a reference variable, creating an alias for notation that you do not want to type each time the item is referenced in code.

**Platform:** All

**Parameters:**
- Variable name (of type Item reference)
- Notation for an item (can be a calculation)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Set reference variable-name to notation
```

This command assigns an alias for an item of notation in a reference variable. The variable must be a local, format, or library variable of type Item reference.

For example, in the initialization procedure for a window, the notation for a field on the window is stored in the reference variable `FREF`:

```omnis
Format variable FREF (Item reference)
Set reference FREF to $cwind.$objs.TOTAL
; now set the color of the TOTAL field
Calculate FREF.$forecolor as 6
```

**See also:** Format variable