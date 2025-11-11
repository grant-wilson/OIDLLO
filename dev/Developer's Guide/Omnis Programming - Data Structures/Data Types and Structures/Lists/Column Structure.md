# Column Structure

You specify the column structure for a list with the `Define list` command. This command takes as parameters a file format or a list of field or variable names. The `..` ellipsis notation specifies a range of fields in the order listed in the Field names window.

```omnis
Format variable F_LIST1 (List)    ; declare variable

Set current list F_LIST1          ; make it current list

Define list {FITEMS,#1..#5,#S5}   ; define column structure

; List contains all fields from FITEMS, plus #1,#2,#3,#4,#5,#S5

Build list from select table      ; build list from SQL

    ; query
```