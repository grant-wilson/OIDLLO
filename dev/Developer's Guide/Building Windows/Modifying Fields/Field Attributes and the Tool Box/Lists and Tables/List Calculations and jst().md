# Auto Extendible

Allows user to extend list by tabbing out of the last field in the bottom row; `#LM` limits the number of rows in the list.

# Enterable

Make the row section enterable so the user can enter the fields and manipulate their contents; leaving this unchecked makes the table read only.

## Tabbing Order

In general, the tabbing order of the fields inside a table starts from the table header section, then to the column header section, and finally to the row section. This supersedes the ordering implied in the normal field numbers.

## Modifying Section Sizes

Once you've specified the sections, you can modify the sizes using special handles labeled "H", "C", and "R" for table header, column header, and row section, respectively. You drag the appropriate line header up or down to resize the section. You can then add objects to the headers by placing display fields, text fields, or background objects within them. You can drag additional fields into the row section; you delete fields by deleting them from the window format with the Delete key or the trash can in the tool box.

> **Note:** When you move between the same fields in different rows in a table, Omnis does not generate `#MOUSEENTER` or `#MOUSELEAVE` events.

# List Calculations and jst()

The Calculation field lets you enter an Omnis expression to format the list rows. You will find that most if not all such calculations are variations on the `jst()` function.

## Column Alignment

If you want all the `C_NAME` values to line up in a column, for example, you can use the `jst()` function to fix the column width of the `C_COMPANY` field (say, 20 characters) so that all the subsequent `C_NAME` values line up:

```omnis
jst(C_COMPANY, '20X', C_NAME, '22X')
```

> **Important:** By adding an X after the column width, the data truncates to the column width. You must use a non-proportional font such as Courier or Monaco if the columns are to line up properly.

> **Note:** Calculation fields for tables are different, since tables have individual fields within the table field; see below.

## Right Justifying Numbers

You can right justify numbers, for example, with `jst()`:

```omnis
jst(C_NAME, '20X', C_TEL, -18)
```

This expression left justifies the `C_NAME` in a field of twenty characters and right justifies the value of `C_TEL` in a field of eighteen characters.

## Dynamic Calculations

You can change the calculation dynamically, resulting in reformatting of the list, with the `evalf()` function. For example, you can specify the calculation in the tool box as `evalf(#S1)`, using the built-in `#S1` string variable. You can then calculate the formatting function in a procedure, assigning the string to `#S1`.