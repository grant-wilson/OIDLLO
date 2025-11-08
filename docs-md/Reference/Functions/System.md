System

System information such as the current printer name, the pathname of the current library, the screen width
or height in pixels, and so on, can be obtained using the sys() function and the appropriate number
argument.

sys()

sys(number)
Returns system information depending on a number argument. See below for a list of number
values:

number

System information returned

1

2

3

4

5

6

Returns the Omnis version number.

Returns the Omnis program type byte: bit 0 = full program (value 1), bit 1 = runtime (value 2),
bit 2 = evaluation (value 4), bit 3 = integrated (value 8). For example, an integrated runtime
evaluation returns 14, that is 2+4+8. A negative value indicates a US version. Note that Omnis 7
version 3 does not support the use of evaluation and integrated versions of the Omnis program.

Returns your company name entered on installation.

Returns your name entered on installation.

Returns the serial number entered on installation.

Returns the platform code of the current Omnis: 'W' = Windows, 'M' = Macintosh, 'S' = OS/2,
‘N’ = NT, ‘U’ = Unix.  Other platform codes will be added when they become available.

10

Returns the pathname of the current open library file.

11,..,20 Returns the pathname(s) of the current open data file segment(s) (empty if none are open).

21

22

23

24

Returns the pathname of the current print file name (empty if not open).

Returns the pathname of the current import file name (empty if not open).

Returns the current port name (empty if no port open).

Returns the current report destination, for example, Printer, Screen, Page Preview (Printer is the
default).

30,..,49 Returns the name of the installed user-defined menu(s) starting from the left-most menu (empty if

none are installed).

50,..,79 Returns the name of the open user-defined window(s) starting with the top window (empty if

none are open).

Returns the current report name (empty if no report set).

Returns the current search name (empty if no search set).

Returns the main file name (empty if no main file set).

Returns the number of records in main file.

Returns a list of enter data messages.

Returns the name of currently executing procedure in the form format/procedure number.

80

81

82

83

84

85

100

101

102

103

104

105

106

107

108

109

110

111

Returns 1 (true) if the mouse is present, 0 otherwise.

Returns the current printer name (empty if not connected).

Returns 1 (true) if colors/gray scale are available, 0 otherwise.

(Macintosh only) Returns 1 if MultiFinder is running, 0 otherwise (empty on other platforms).

Returns the screen width in pixels.

Returns the screen height in pixels.

(Macintosh only) Returns the application heap size in bytes (empty on other platforms).

(Macintosh only) Returns the current free memory in bytes in the application heap after adding
memory used for discardable objects (empty on other platforms).

(Macintosh only) Returns the current free memory in bytes in the application heap without adding
memory used for discardable objects (empty on other platforms).

Returns the unused memory in bytes. Omnis attempts to use this for sorting and lists.

Returns the PC or Macintosh CPU type. On the PC, 0 = 8086, 1 = 80186, 2 = 80286, 3 = 80386,
4 = 80486, 5 = Pentium. On the Macintosh, 0 = 68000, 2 = 68020, 3 = 68030.

(Macintosh only) Returns the Apple ROM version: 117 = Plus, 118 = SE, 120 = II & SE30, 121
= SI, 124 = IIsi, CI & FX.

112

(Macintosh only) Returns 1 (true) if balloon help is available, 0 otherwise.

113

114

130

131

132

133

134

135

136

137

138

(Macintosh only) Returns 1 (true) if Publish and Subscribe is available, 0 otherwise.

(Macintosh only) Returns 1 (true) if Apple events are available, 0 otherwise.

Returns the server name for the current session. For example, 'DAL version [1.2 r0]', 'Oracle
version [1.2 r0]' (empty if no server connected).

Returns the SQL error code, or 0 for no error.

Returns the SQL error text for the current error code (empty if not available).

Returns the number of columns for the current Select table.

Returns the number of rows processed by the previous Insert, Delete, or Update statement.
Returns 0 for most other statements.

Returns the number of rows fetched from the Select table.

Returns the name of the current cursor.

Returns the name of the first cursor in creation order which is in the same session as the current
cursor.

Returns the number of Result sets to come back from the server following a Select. Returns 0 if
no more results.

113

114

130

131

132

133

134

135

136

137

138

(Macintosh only) Returns 1 (true) if Publish and Subscribe is available, 0 otherwise.

(Macintosh only) Returns 1 (true) if Apple events are available, 0 otherwise.

Returns the server name for the current session. For example, 'DAL version [1.2 r0]', 'Oracle
version [1.2 r0]' (empty if no server connected).

Returns the SQL error code, or 0 for no error.

Returns the SQL error text for the current error code (empty if not available).

Returns the number of columns for the current Select table.

Returns the number of rows processed by the previous Insert, Delete, or Update statement.
Returns 0 for most other statements.

Returns the number of rows fetched from the Select table.

Returns the name of the current session.

Returns the name of the first cursor in creation order which is in the same session as the current
cursor.

Returns the number of Result sets to come back from the server following a Select. Returns 0 if
no more results.

