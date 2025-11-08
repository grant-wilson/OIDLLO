Set character mapping

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Name of map file

Set character mapping {map-name}

This command loads a character mapping file for the current session. Character translation can be required
when the data stored on the server has not originated from Omnis, and the data uses a different character
set. The differences usually affect extended character sets which support non-ASCII values (that is, greater
than 127).

Two translation tables must be created, one for characters coming IN to Omnis, the other for characters
OUT of Omnis to the server. They are given the same name but with extensions .IN and .OUT, respectively.
They must be placed in a subdirectory/folder CHARMAPS in EXTERNAL (under Window) or in the
Omnis Extensions folder (on the Macintosh). For example, the mapping for EBCDIC would be defined in
files EBCDIC.IN and EBCDIC.OUT, and would be loaded with:
Set character mapping {EBCDIC}

The mapping affects the current session only, and different tables can be loaded for each session in use.
Set current session {Session_1}
Set character mapping {ANSIDOS}
Set current session {Session_2}
Set character mapping {EBCDIC}

