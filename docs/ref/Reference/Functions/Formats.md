# Format Comparison Functions

The `fdif()` and `fundif()` functions are used primarily for comparing and restoring versions of an Omnis library format. The `fdif()` function creates a list of differences between different versions of the same format, and `fundif()` uses this list and a later version of the same format to restore an earlier version.

## fdif()

**Syntax:**

```omnis
fdif(format1, format2)
```

Returns a list of differences between two formats `format1` and `format2`. The first parameter is the older format, and the second parameter is the newer format.

The `fdif()` function returns a binary representation of differences between two Omnis library formats of the same type. For example, two versions of the same window format can be compared.

If an error occurs during execution, the flag is set to false. `#ERRCODE` will contain the error number, and `#ERRTEXT` will contain the error text. Examples of error text for `fdif()` are:

- "Formats are of different types and cannot be compared."
- "One of the formats to be compared has an invalid structure. (One of the formats may be corrupt.)"

If no error occurs, the returned binary representation will contain data items of objects which have changed between the two formats.

**Example:**

```omnis
Local Variable DIF_LIST (BINARY)
Local Variable OLD_FORMAT (BINARY)
Local Variable NEW_FORMAT (BINARY)
; prepare for fdif()
Calculate OLD_FORMAT as $windows.window1.$formatdata
Calculate NEW_FORMAT as $windows.window2.$formatdata
Calculate DIF_LIST as fdif(OLD_FORMAT,NEW_FORMAT)
If (#ERRCODE)
    OK message (High position,Sound bell) {[#ERRTEXT]}
    Quit procedure
End If
```

## fundif()

**Syntax:**

```omnis
fundif(list, format)
```

Uses the list of differences created by `fdif()` to restore an older version of the same format.

The `fundif()` function is used to roll back the changes made to a format after having compared two versions of the same format with `fdif()`. The list of binary differences must be passed to an older version of the same format.

**Example:**

```omnis
; having created DIF_LIST with fdif()...
Calculate OLD_FORMAT as fundif(DIF_LIST,NEW_FORMAT)
If #ERRCODE
    OK message (Sound bell) {[#ERRTEXT]}
    Quit procedure
End If
; now assign the binary field containing the
; format to a window format
Calculate #1 as w1.$formatdata.$assign(OLD_FORMAT)
If #1=0  ;; format in OLD_FORMAT is not valid window
    OK message (Sound bell) {The assign has failed...}
    Quit procedure
End If
```

**Note:** You can store multiple sets of differences or "revisions" of a format and, at any time, "reconstruct" an earlier version by successively applying the `fundif()` function against that particular format.