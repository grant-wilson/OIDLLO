# List Display Formatting

You can dynamically format list columns by calculating the display format. For example:

```omnis
Calculate #S1 as 'jst(NAME,23,TOWN,8)'
```

If you then change the text in `#S1` in a subsequent procedure, the list changes appearance when you next redraw it.

## Dynamic Column Width Example

This example procedure fragment takes a SQL select table with four columns and determines the width of the columns, then formats the list display accordingly:

```omnis
Format variable DISPLAY

Set current list L_RESULTS

Define list {ColName,ColType,ColWidth,NumType)

Describe results { L_RESULTS }

; L_Results now holds the widths in 3rd field

Calculate DISPLAY as 'jst(COL1, L_Results(3,1), COL2, L_Results(3,2), COL3, L_Results(3,3), COL4, L_Results(3,4))'

Redraw lists (All lists)
```

# Searching in Lists

All Omnis list fields have a built-in search facility. When you select a list field, you can type the first few characters of the text you want to find, and Omnis finds that line in the list. You can use an asterisk (`*`) to stand in for a number of arbitrary characters.

For example, `*s` searches for the first line that contains the character S. The string `s1*s2*s3` finds the line starting with s1 and containing strings s2 and s3. Omnis beeps if it cannot find a line that matches your search string.