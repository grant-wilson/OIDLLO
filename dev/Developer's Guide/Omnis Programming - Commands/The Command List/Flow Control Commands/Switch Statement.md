# Switch Statement

The Switch statement lets you check an expression against a series of values, taking a different action for each. You would use a Switch command when you have a series of possible values and a different action to take for each value.

For example, say you had a local character variable that represented an enumerated type having three possible values, "A", "B", and "C".

```omnis
Parameter PAR_String(character 10)

Local variable LV_Letter = mid(PAR_String, 1, 1)

Switch LV_Letter

Case 'A'

; Process for A

Case 'B'

; Process for B

Case 'C'

; Process for C

Default

OK Message {[LV_Letter] instead of A, B, or C}

End switch
```