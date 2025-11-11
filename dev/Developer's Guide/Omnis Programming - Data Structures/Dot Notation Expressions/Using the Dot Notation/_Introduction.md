# Using the Dot Notation

Given the attribute and object trees, you now have all the information you need to build dot notation expressions. There are some special features you need to know about in addition to the attributes.

To start with, you need to remember that you are building a path through the object tree when you build a notation expression. You do not, however, need to specify the entire path; you need give only the expression elements necessary for Omnis to identify the object unambiguously.

## Special Object References

The following special object references are available:

- `$root` (Root)
- `$prefs` (Omnis Preferences)
- `$modes` (Modes)
- `$cproc` (Procedure)
- `$cobj` (Open Window) - See `$root.$winds.open window name`
- `$cformat` (Format) - See `$root.$formats.format name`
- `$cdata` (Data File) - See `$root.$data.data file name`
- `$cwind` (Open Window) - See `$root.$winds.open window name`
- `$topwind` (Open Window) - See `$root.$winds.open window name`
- `$dlib` (Library) - See `$root.$libs.library name`
- `$clib` (Library) - See `$root.$libs.library name`

## Omittable Attributes

You can leave off any of the following attributes:

- `$root`
- `$clib`
- `$libs`
- `$datas`
- `$files`
- `$vals`
- `$constants`
- `$hashvars`
- `$libvars`
- `$fvars`
- `$lvars`

**Note:** You can use the `$canomit` attribute of the standard type to test any attribute. If `$canomit` is true, you can leave out that attribute. Also, the Omnis Reference manual gives the short names for attributes as well as the full names.

**Note:** You can also use references (see the section below) to refer to an object, then use the reference variable to stand for the part of a dot notation expression up to that object.

## Dynamic Notation with Square Brackets

You can use the square bracket notation to build dot notation expressions dynamically, substituting in parts of the expression at runtime. For example:

```omnis
Calculate lTitle as $windows.[FNAME].$head.$title
```

This will substitute in the string in the variable `FNAME`. You can even build attribute names this way. For example, if you wanted to build an expression to retrieve some attribute of a window detail in the top window, you could prompt for the field and attribute names and supply them as a variable in the following command:

```omnis
Calculate lAttributeValue as $topwind.$objs.[FIELDNAME].[ATTRIBUTE]
```

**Note:** If you use double brackets in an expression, such as `[[$S1]]`, meaning you want the value of the value of `$S1`, you must use a notation expression instead, as Omnis interprets the string `"[["` as a single bracket.

```omnis
OK message { Error in [[$S1]] }  ; this fails

OK message { Error in [$hashvars.[#S1]] }   ; this works
```

## Special Characters and Escape Sequences

**Important:** The Omnis interpreter uses spaces, numbers, and special characters to delimit notation expressions. If you must specify a name for an object in a group that starts with a space or number or that has special characters, you need to surround the name with special escape characters, two double slashes. Omnis passes anything between double slashes directly into the notation expression parser without interpreting it. For example:

```omnis
Calculate $windows.//123Window//.head.$showgrid as kTrue
```

This passes the window name "123Window" through as a name; without the slashes, it would have a syntax error.

## Using Constants

**Note:** You should always use the constants such as `kTrue` when assigning values to dot notation attributes. See the Omnis Reference manual for the constants associated with each attribute. That manual also lists the constants separately from the attributes. See the section on Predefined Constants in expressions above.