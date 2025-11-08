Report Header
Notation

[$root.$libs.LIBRARYNAME.]
$reports.REPORTNAME.$head.Attribute

Attribute

a report format header attribute

A report header stores the complete definition of a report: the margin settings, the label parameters (if the
report is a label report), a list of sort fields, and so on. Attributes that return a measurement are in inches or
centimeters depending on $root.$prefs.$usecms.

Attribute
$topmargin
$leftmargin
$bottommargin
$recordspacing
$repeatfactor
$islabel
$labelcount
$labelwidth
$isexport
$exportformat

$islist

Can assign Description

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

report top margin
report left margin
report bottom margin
report record spacing
report repeat factor
true for a label report
number of labels across the page
width of each label
true if you print the report using an export format
export format used by the report: kEXdif, kEXsylk, kEXdBase,
kEXlotus, kEXcommas (comma-delimited), kEXtabs (tab-delimited),
kEXopl (one field per line), or kEXodt (Omnis data transfer)
true if the report uses data from a list

$mainfile
$mainlist
$sorts
$showgrid
$aligntogrid
$sizetogrid
$horzgrid
$vertgrid
$showprinterpagesize

$horzpages

YES
YES
NO
YES
YES
YES
YES
YES
YES

YES

name of the main file
report main list
group of report sort fields
true if show grid is enabled
true if align to grid is enabled
true if size to grid is enabled
horizontal grid size
vertical grid size
true if design mode shows the width of the printer page, after taking
margins into account
true if the report is to print horizontal pages

