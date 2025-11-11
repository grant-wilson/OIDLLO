# Character External Functions

The following external functions provide precise character conversion capabilities for Windows versions of Omnis. These functions offer more accurate character conversion than the built-in `asc()` and `chr()` functions, particularly for character values over 128.

Functions in this category: `AnsiChar()`, `AnsiCode()`, `AnsiFlag()`, `OemChar()`, `OemCode()`, `OmnisChar()`, `OmnisCode()`

**Important Notes:**
- These functions are available for Windows versions only
- For values over 128, they provide more precise conversion than `asc()` and `chr()`
- For values below 128, there is no difference and these functions need not be used
- `AnsiFlag()` is aware of the `$ansiforascandchr` Omnis root preference
- Conversion between different character sets is not always reversible (e.g., the ANSI copyright symbol converts to an OEM lower-case "c", which cannot convert back to a copyright symbol)

**Common Parameters:**
- `string` - A Character field, variable, or string literal
- `index` - A short integer variable or value indicating the character position
- `code` - A value between 1 and 255 (generally between 128 and 255)

## AnsiChar()

**Syntax:**
```omnis
AnsiChar(code)
```

Returns a string containing the ANSI symbol for the specified code. The result can be displayed with an ANSI or TrueType font like New Times Roman or Arial.

## AnsiCode()

**Syntax:**
```omnis
AnsiCode(string, index)
```

Returns the ANSI character code for the character at the specified index position within the string.

## AnsiFlag()

**Syntax:**
```omnis
AnsiFlag()
```

Returns the state of the `$ansiforascandchr` Omnis root preference as either `0` (disabled) or `1` (enabled). This flag controls how the internal `asc()` and `chr()` functions behave:
- When enabled: both functions use the ANSI character set
- When disabled: both functions use the Omnis character set

The default is disabled, but the flag can be changed by:
- Editing the Omnis7.ini file and adding `AnsiForAscAndChr=1`
- Using the Notation: `$root.$prefs.$ansiforascandchr`

## OemChar()

**Syntax:**
```omnis
OemChar(code)
```

Returns a string containing the PC symbol for the specified code. The result can be displayed with the Windows Terminal font, as these characters are intended for DOS use only.

## OemCode()

**Syntax:**
```omnis
OemCode(string, index)
```

Returns the current PC character code for the character at the specified index position within the string. The result depends on the nationality and code-page used, as installed by Windows setup.

## OmnisChar()

**Syntax:**
```omnis
OmnisChar(code)
```

Returns a character for the specified code as defined by the Omnis character set. The code for a character can be found using `OmnisCode()`. These characters are intended for Macintosh computers, but most can be displayed with a full TrueType font. A few can be displayed only with an Accuware font, and some will have no representation.

## OmnisCode()

**Syntax:**
```omnis
OmnisCode(string, index)
```

Returns the Omnis code or character value/number (equivalent to Macintosh) for the specified character within a string.

**Example:**
```omnis
Calculate #1 as OmnisCode('ABC', 1)
; returns the Omnis code for the first character
```