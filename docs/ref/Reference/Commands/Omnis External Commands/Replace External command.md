# Replace

The Replace external package contains a single command used to replace one substring with another within a string.

**Platform:** All

**Parameters:**
- Source string
- Target string
- Replacement string
- Start position (0 is the first character)
- Occurrences (-1 for all occurrences)
- Return field (same as Source to replace)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**

```omnis
Replace (source,target,replacement,start-position,occurrences) [with return value return-field]
```

## Description

This command replaces the substring `target` within the string `source` with the new string specified by `replacement`. The `Replace` command starts replacing `target` at the first character (0 is the first character in the source string), unless `start-position` is given a positive integer value. `Replace` will replace `target` the number of times specified by `occurrences`, with negative one (-1) causing all occurrences to be replaced. 

The result is placed in `source` unless a different field or variable is specified in `return-field`. If you perform a replace operation, remember to redraw the field to display the new value.

## Examples

```omnis
Call external Replace(NOTES,'_',' ',0,-1) with return value NOTES
; replaces all occurrences of underscores with spaces
; and places the result in the source field
```

```omnis
Call external Replace(NOTE1,chr(65),'a',9,2) with return value NOTE2
; replaces the first two occurrences of capital A in the
; source field NOTE1 with lower case a, starting at the
; 10th character and places the result in NOTE2
```