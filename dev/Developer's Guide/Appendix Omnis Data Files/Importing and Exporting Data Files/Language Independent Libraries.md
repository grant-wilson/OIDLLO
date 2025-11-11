# Language Independent Libraries

If you design your library for use with a different language version of Omnis, watch out for the fact that the names of the export formats can be translated in Omnis even though your library is expecting to use the English names. 

The solution to the problem is to use the `Build export format list` command to create a list of available formats and to use a number between 1 and `#LN` to select the appropriate format.

```omnis
Else
  Calculate #S2 as con(#S2,#S1)
End If
```

## Example: Language-Independent Export Format Selection

```omnis
; This is language dependent
Set export format {Delimited (tabs)}

; this is universal
Set current list LOCAL_LIST
Build export format list (Clear list)
Set export format {[LOCAL_LIST(1,6)]}

; Line 6 is tab delimited in all language versions
```