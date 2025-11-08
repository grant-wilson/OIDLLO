Replace External command

The Replace external package contains one command only. Replace is an external routine that is used to
replace one substring with another.

Replace

Platform:
Parameters:

All

Reversible:

NO

Flag affected:

NO

Source string
Target string
Replacement string
Start position (0 is set as the first character)
Occurrences (-1 for all occurences)
Return field (same as Source to replace)

Syntax:

Replace (source,target,replacement,start-position,
occurrences) [with return value return-field ]

This command replaces the substring target within the string source, with the new string specified by
replacement. The Replace command will start replacing target at the first character (0 is set as the first
character in the source string), unless start-position is given a positive integer value. Replace will replace
target the number of times specified by occurrences, with negative one (-1) causing all occurrences to be
replaced. The result is placed in source unless a different field or variable is specified in return-field. If you
do a replace remember to redraw the field to display the new value.

See the following example.

Call external Replace(NOTES,'_',' ',-1) with return value NOTES
; replaces all occurrences of underscores with spaces
; and places the result in the source field
Call external Replace(NOTE1,chr(65),'a',9,2) with return value NOTE2
; replaces the first two occurrences of capital A in the
; source field NOTE1 with lower case a, starting at the
; 10th character and places the result in NOTE2

