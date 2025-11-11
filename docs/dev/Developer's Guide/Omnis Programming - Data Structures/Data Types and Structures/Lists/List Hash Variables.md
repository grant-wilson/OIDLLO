# List Hash Variables

Omnis has several hash variables that give you information about or let you do things to the current list.

## Example: Incremental List Loading

```omnis
Local variable MORE (Number 0 dp)

Calculate MORE as 50

Calculate #LM as MORE

Repeat

Build list from select table

If flag true

Calculate #LM as #LM + MORE

Redraw lists

End If

Until flag false

; Flag is false after all rows have been retrieved
; the Build list does a series of Fetches,
; the last one making the flag false
```

This example demonstrates using the `#LM` hash variable to control the maximum number of rows loaded into a list. The list is built incrementally by adding `MORE` rows in each iteration until all rows have been retrieved (indicated by the flag becoming false).