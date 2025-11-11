# List Comparison

```omnis
Calculate %C as 1
Calculate %R as 1

Repeat
   Repeat
      If LIST1(%C,%R)<>LIST2(%C,%R)
         OK message {Error in Column [%C], Row [%R]}
      End If
      Calculate %C as %C+1
   Until %C>LIST1.$colcount
   
   Calculate %C as 1
   Calculate %R as %R+1
Until %R>#LN
```

# Selecting List Lines

You can select one or more lines in a list. Each list has two select states: the saved and current selections. The current selection is the set of lines selected right now; the saved selection is the set of lines that was selected just before the current selection became current.

## Selection Commands Example

The following example introduces some of the selection commands and illustrates their use:

```omnis
Set current list #L1
Define list (Store long data) {#1,#S5,#2}

Calculate #1 as 1
Repeat
   Calculate #S5 as chr(#1)
   Calculate #2 as mod(#1,2)
   Add line to list
   Calculate #1 as #1+1
Until #1=6

Set search as calculation {#2=1}
Select list lines (all lines)
Save selection for line(s) (All lines)
Deselect list lines (all lines)
Search list (From start,Select matches (OR))
; This selects lines 1,3,5

XOR selected and saved (All lines)
; Lines 2 and 4 should now be selected
```

## Copying Selected Lines Between Lists

One common use of lists is to allow the user to select multiple lines in one list and copy all those lines to another. The `For each line in list (Selected lines only)` command allows you to step through the selected lines in a list and copy them to a new list:

```omnis
Set current list LL1

For each line in list LL1 (Selected lines only)
   Load from list
   Set current list LL2
   Add line to list
   Set current list LL1
End For
```