Character External functions

AnsiChar()
AnsiCode()
AnsiFlag()
OemChar()
OemCode()
OmnisChar()
OmnisCode()
These external functions are available for the Windows version only. They offer more precise character
conversion than the asc() and chr() built-in functions. For values over 128 there is no difference and they
need not be used. AnsiFlag() is aware of the $ansiforascandchr Omnis root preference.

For each function string can be either a Character field or variable, or a string literal. The index argument is
a short integer variable or value, and code is a value between 1 and 255 (generally between 128 and 255).

Conversion between different character sets is not always reversible. For example, the ANSI copyright
symbol will convert to an Oem lower-case "c". The character code is now below 128, and so it will not
convert back to a copyright symbol via AnsiChar() or OmnisChar().

AnsiChar()

AnsiCode()

AnsiFlag()

OemChar()

OemCode()

AnsiChar(code)
Returns a string containing the ANSI symbol for the specified code. The result can be
displayed with an Ansi or TrueType font like New Times Roman or Arial.

AnsiCode(string,index)
Returns the ANSI character code for the specified string.

AnsiFlag()
Returns the state of the $ansiforascandchr Omnis root preference (either 0 for disabled
or 1 for enabled). This flag controls how the internal asc() and chr() functions behave.
When enabled both functions use the ANSI character set, when disabled both use the
Omnis character set. The default is disabled but the flag can be changed either by
editing the Omnis7.ini file and adding AnsiForAscAndChr=1, or via the Notation as
$root.$prefs.$ansiforascandchr.

OemChar(code)
Returns a string containing the PC symbol for the specified code. The result can be
displayed with the Windows Terminal font, since these characters are intended for
DOS use only.

OemCode(string,index)
Returns the current PC character code for the specified string. The result will depend
on the nationality and code-page used, as installed by Windows' setup.

OmnisChar()

OmnisCode()

OmnisChar(code)
Returns a character for the specified code as defined by the Omnis character set. The
code for a character can be found using OmnisCode(). Obviously these are intended for
a Macintosh computer, but most can be displayed with a full TrueType font. A few can
be displayed only with an Accuware font, and some will have no representation.

OmnisCode(string,index)
Returns the Omnis code or character value/number (equivalent to Macintosh) for the
specified character within a string.
Calculate #1 as OmnisCode(‘ABC’,1)
; returns the Omnis code for the first

