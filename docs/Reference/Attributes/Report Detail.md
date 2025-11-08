Report Detail
Notation

[$root.$libs.LIBRARYNAME.]
$reports.REPORTNAME.$objs.OBJNAME.Attribute

Attribute

a report format object attribute

A report detail can be a report field, graphic object (line or background picture), or report section marker.
Report fields are of entry or picture type. A report section can be one of several types set by $sectiontype.
Attributes that return a measurement are in inches or centimeters depending on $root.$prefs.$usecms. To
add a new object, use $add(type,top,left,height,width).

Attribute
$name
$canassign
$ident
$objtype

$lineno
$lineoffset
$left
$height
$width
$floating
$fieldname

Can assign Description

YES
NO
NO
YES

YES
YES
YES
YES
YES
YES
YES

name of the report format object
true if you can change the report format object's value
unique numeric identifier of the report format object within its group
object type: kEntry, kPictureobj, kText, kRect, kRoundrect, kOval, kLine,
kBackpicture, or kSection
report line number of the object
offset of the object from the top of the line
position of the lefthand edge of the object
height of the object as the number of lines
width of the object
true for a floating report field
field name of the object

$text
$picture
$visible
$calculated
$totaled
$autofind
$dupblanks
$nolineifempty
$nosecifempty
$zeroempty
$shownulls
$negbrackets
$showcommas
$noscale
$sectiontype

$pagemode
$pagespacing
$startmode

$startspacing
$userecspacing

YES
NO
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES
YES

YES
YES
YES

YES
YES

text or calculation stored with the object
picture stored with the object
true if the object is visible
true for calculated fields
true for totaled fields, false when $totalmode is kTmNone (see below)
true for automatic find fields
true for duplicates blank fields
true for no line if empty fields
true for skip section if empty fields
true for zero shown empty fields
show nulls attribute for the object
true for show negatives with brackets fields
true for show numbers with commas fields
true for do not scale picture fields
section header type: kHeading, kRecord, kSubtotalhead, kTotals,
kPositioning, kEndreport, kSubtotal1..9, kSubtotalhead1..9, kReporthead,
kFooter
page break mode for section header: kNobreak, kNewpage, or kTestspace
page break spacing for section header
start mode for section headers: kFollow, kFromtop, kFromend,
kFromtopmarg, or kFrombottommarg
start spacing measurement for section header
true for use record spacing after record section headers

$forecolor

$backcolor

$font
$fontsize
$fontextra
$fontstyle

$align
$backpattern
$linestyle
$desgroup
$deslock
$horzslide
$horzextend
$pixheight
$totalmode

$formatstring
$formatmode

YES

YES

YES
YES
YES
YES

YES
YES
YES
YES
YES
YES
YES
NO
YES

YES
YES

foreground color of the object: number between 1 and 16 corresponding to
the color table entry or one of the color constants
background color of the object or window: number between 1 and 16
corresponding to the color table entry or one of the color constants
font for the text
font size for the text
extra text spacing for report objects
font style for the text; this is a constant or the sum of constants: kPlain,
kBold, kItalic, kUnderline, kOutline, kShadow
alignment or justification of the object: kLeft, kRight, or kCenter
background pattern of the object or window
line style for drawing the object border
identifier of the head object of this group
true if this object is locked in design mode
true for horizontally sliding report fields
true if the object extends horizontally
returns the height of the object in pixels
totaling mode for report fields, one of the following constants: kTmNone,
kTmTotal, kTmAverage, kTmCount, kTmMinimum, or kTmMaximum
formatting string for the object
type of formatting string for the object, one of the following: kCharacter,
kInteger, kNumber, kDate

