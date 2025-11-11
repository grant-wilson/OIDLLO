# For Loops

The `For` command lets you loop for a specific number of iterations.

## Basic For Loop Example

```omnis
Parameter PAR_String(Character 1)

Local Variable LV_Counter (Short integer (0 to 255)) = 1
Local Variable LV_Result (Character 10)

For LV_Counter from 1 to 10 step 1
   Calculate LV_Result as con(LV_Result, PAR_String)
End for
```

This builds a string of ten input strings: "AAAAAAAAAA" if you pass in the letter "A".

## Looping Through List Lines

A common use for the `For` command is the special case of looping through all the elements in the current list:

```omnis
Parameter PAR_List

Set current list PAR_List

For each line in list from 1 to #LN step 1
   ; process the line
End for
```

This code loops through all the lines in the list, processing each one.