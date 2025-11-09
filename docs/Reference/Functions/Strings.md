# String Functions

Omnis provides a comprehensive set of string manipulation functions for operations including concatenation, substring extraction, string comparison, and case conversion. The case of the string is often important when performing these operations. When included in calculations, strings must always be enclosed in quotation marks; single or double quotes can be used.

This category includes the following functions: `asc()`, `len()`, `cap()`, `low()`, `chk()`, `mid()`, `chr()`, `pos()`, `con()`, and `upp()`.

## asc()

**Syntax:**
```omnis
asc(string,number)
```

Returns the ASCII value of a character in a string. The position of the character is specified by `number`. The value returned is between 0 and 255, or -1 if `number` is less than 1 or greater than the length of `string`.

**Examples:**
```omnis
asc('Quantity',1)  ;; returns 81, that is the ASCII value of the 1st character
asc('Car',3)  ;; returns 114, that is the ASCII value of the 3rd character
asc('Train',7)  ;; returns -1
```

## cap()

**Syntax:**
```omnis
cap(string)
```

Returns the capitalized representation of a string, that is, the first letter of each and every word in the string is capitalized.

**Examples:**
```omnis
cap('gRaVeS, hutton, MONKS')  ;; returns 'Graves, Hutton, Monks'
cap('on the 8th day')  ;; returns 'On The 8th Day'
```

## chk()

**Syntax:**
```omnis
chk(string1,string2,string3)
```

Returns true or false depending on a character-by-character comparison of `string1` with `string2` and `string3` using the ASCII value of each character for the basis of the comparison.

First, each character of `string2` is compared with the corresponding character of `string1` to ensure that, for each character, `string2<=string1`. A character is said to be less than or greater than another character if its ASCII code is less than or greater than the ASCII code of the corresponding character.

Second, provided `string2<=string1`, each character of `string1` is compared with the corresponding character of `string3` to ensure that, for each character, `string1<=string3`.

If both conditions are true, that is `string2<=string1` and `string1<=string3` are both satisfied, the function returns true, otherwise it returns false.

**Examples:**
```omnis
chk('b','','c')   ;; the second string is a null
                  ;; returns true because 'b'>'' and 'b'<'c'

chk('B','B','C')  ;; returns true because 'B'='B' and 'B'<'C'

chk('SD04','AA00','ZZ99')
;; returns true, since for each character of the respective
;; strings, it is true that 'SD04'>'AA00' and 'SD04'<'ZZ99'.
;; That is, S>=A, D>=A, 0>=0, 4>=0
;; and S<=Z, D<=Z, 0<=9, 4<=9

chk('SDA4','AA00','ZZ99')
;; returns false, since in comparing the strings 'SDA4' and 'ZZ99',
;; the character 'A'>'9'

chk('SDA4','AA00','ZZ99') + 1 = 0 + 1  ;; returns 1
```

## chr()

**Syntax:**
```omnis
chr(number1[,number2]...)
```

Returns a string by converting ASCII codes to characters. The first character of the resulting string has ASCII value `number1`, second character ASCII value `number2`, and so on. Any argument with a value less than zero or greater than 255 is ignored.

**Notes:**

Only normal printable characters should be stored in Character or National fields. Since Omnis uses the character with ASCII value 0 as the end of string marker, if you use this character in any other way, the part of the string following the 0 value is ignored. Control characters in the data file may also cause problems when trying to import or export data. Records with index fields which contain characters with ASCII value 255 may not have the correct index order. It is safe, however, to have unprintable characters in the text for the Transmit text commands.

**Examples:**
```omnis
chr(66,111,111,107)  ;; returns 'Book'
chr(257,-1,66,111,111,107)  ;; returns 'Book' (first two ignored)
```

## con()

**Syntax:**
```omnis
con(string1,string2[,string3]...)
```

Returns a string by concatenating or combining two or more string values.

**Examples:**
```omnis
Calculate FirstName as 'Dick'
Calculate LastName as 'Rawkins'
con(FirstName,' ',LastName)  ;; returns 'Dick Rawkins'
con('Omnis',' library')  ;; returns 'Omnis library'
con('July ',5,'th 19',97)  ;; returns 'July 5th 1997'
;; Note the use of spaces in the above examples
```

## len()

**Syntax:**
```omnis
len(string)
```

Returns the length of a string, that is, the number of characters.

**Examples:**
```omnis
len('Hello there!')  ;; returns 12
len(abs(-10.25))  ;; is the same as len(10.25) which returns 5
len('Omnis') + 20  ;; returns 25
```

## low()

**Syntax:**
```omnis
low(string)
```

Returns the lower case representation of a string. Any non-alphabetic characters in the string are unaffected by `low()`.

**Examples:**
```omnis
low('DAVID')  ;; returns 'david'
low('OrAcLe7')  ;; returns 'oracle7'
low(1017)  ;; returns '1017'
mid(low(PERIPHERAL),3,3)  ;; returns 'rip'
```

## mid()

**Syntax:**
```omnis
mid(string,position,length)
```

Returns a substring of a specified length, starting at a specified position, from a larger string. If `position` is less than 1 it is taken as 1, that is the first character; if it is greater than the length of the string, an empty string is returned. If `length` is greater than the maximum length of any substring of `string` starting at `position`, then the returned substring will be the remainder of `string` starting at `position`.

**Examples:**
```omnis
mid('Information',6,3)  ;; returns 'mat'
int(mid(12.45,2,3))  ;; is the same as int('2.4'), returns 2
mid('interaction',6,24)  ;; returns 'action'
```

## pos()

**Syntax:**
```omnis
pos(substring,string)
```

Returns the position of a substring within a larger string. The substring must be contained within `string` in its entirety for the returned value to be non-zero.

**Examples:**
```omnis
pos('Mouse','Mickey Mouse')  ;; returns 8
pos('mouse','Mickey Mouse')  ;; returns 0, note case
pos(' ','J Smith')  ;; returns 2, that is the position of the space character
```

## upp()

**Syntax:**
```omnis
upp(string)
```

Returns the upper case representation of a string. Any non-alphabetic characters in the string are ignored.

**Examples:**
```omnis
upp('Author')  ;; returns 'AUTHOR'
upp('tEcHgNoSiS')  ;; returns 'TECHGNOSIS'
upp(mid('peripheral'),3,3)  ;; returns 'RIP'
```