Font External functions

FontList()
TextSize()
IsFontInstalled()
These external functions are available for the Windows version only. They indicate which fonts are installed
in your Windows system and the width and depth of a specified text object.

FontList()

FontList(listname)
Returns a list of fonts currently installed in your Omnis system. The listname
parameter is any Omnis list field or variable. A return value of 0 indicates no fonts
found or some error, otherwise 1 is returned indicating a list was built. The Omnis list
field or variable must first be set as current list and then defined as follows:

Column 1
String
variable to
hold name of
the font

Column 2
Numeric variable to
hold value (0..7) for
type of font

Column 3
String variable to hold
a name for the value in
column 2. This will be
combination of
"Raster", "Vector",
"Truetype" together
with "Fixed" or
"Proportional"

Columns 2 and 3 need not be defined, but they can only be omitted from the end of the
list.
Set current list (#L1)
Define list (FONT_NAME,FONT_TYPE,FONT_DESCRIPTION)
If FontList(#L1) <> 0

Redraw lists

End If

TextSize()

TextSize(string,fontname,pointsize,style,width,depth)
Returns the width and depth of the specified text or string. The string parameter can be
a literal string or character field variable; maximum length 255; fontname is the face-
name of the font; pointsize the point-size of the font; style is represented by an integer,
that is, 0 = Normal, 1 = Bold, 2 = Italic, 4 = Underline. The width and depth
parameters hold the returned values. The width parameter is an integer field variable to
hold returned width (pixels)and depth is an integer field variable to hold returned
depth (pixels). A return value of 0 indicates font does not exist or some error,
otherwise 1 is returned indicating the text was found.

Format Variable T_WIDTH (Integer)
Format Variable T_DEPTH (Integer)
Format Variable MY_TEXT (Character)
...
Calculate STYLE as 6  ;; Italic Underline
Calculate FONT_NAME as "Arial"
Calculate FONT_SIZE as 16
If TextSize(MY_TEXT,FONT_NAME,FONTSIZE,

STYLE,T_WIDTH,T_DEPTH)<>0
; adjust something depending
; on T_WIDTH or T_DEPTH

Else

End If

; Font didn't exist

IsFontInstalled()

IsFontInstalled(fontname)
Returns a true or false value indicating whether the named font has been fully installed
into Windows. The fontname argument can be a string literal, character field or
variable.

If IsFontInstalled('MyFont') = 0

Ok message {Cannot run shell without 'MyFont'}

End If

