# Non-Standard Delimiters

Importing fields that use delimiters other than tabs or new lines requires some rather inelegant procedure design. The key to the import side of the problem is to do an `Import field (Single character)` within a loop and add each character to a string until the delimiter is found.

This excerpt illustrates the problem:

```omnis
Calculate #S2 as ''

Calculate #12 as 9
; This is the field delimiter

Calculate #13 as 3
; This is the record delimiter

Repeat
  Import field from file into #S1 (Single character)
  If flag true
    If #S1=chr(#12)
      Call procedure 26 {Got a field}
    Else if #S1=chr(#13)
      Call procedure 27 {Got record}
```