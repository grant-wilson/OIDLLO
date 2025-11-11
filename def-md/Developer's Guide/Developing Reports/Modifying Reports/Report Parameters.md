Graphics and Pictures
As for windows, you can use the four graphics tools to draw variations on rectangles, rounded rectangles,
ovals, and lines.  You can paste pictures into sections as well, just as for windows.  You use the picture tool
to move and size pictures.  See Building Windows for more information.

You can create graphics and pictures that span sections because the length of the text and fields in the
section define the end of a section.  Omnis locks the top left-hand corner of the graphic or picture to the line
on the report where you drew or pasted it, but if you use differently sized fonts in the text and field objects
next to it, the bottom of the graphic will not necessarily line up when you print the report.

See Building Windows for details on using the Arrange menu to align graphics on a grid.

Report Parameters

You can set several options as report parameters through the Parameters dialog.  To display this dialog,
•  Select the Modify>>Parameters option when you have a report design window up

or
•  Click on the Report Parameters pushbutton on the Format Browser tool bar

The report object is separate from the report parameters, so you can use the same format to produce reports
with varied margins, spacing, and other specific attributes.  You can also set all the parameters through
various commands such as Set report parameters, discussed further below under printing.

q Margins

sets the left, top, and bottom margins in inches or centimeters

q Page Setup

displays the printer driver Page Setup dialog

(cid:112)(cid:32) The command Load page setup takes the settings for the current report and uses them for
subsequent reports.   When creating reports for use on both Macintosh and Windows, you
can load a page setup once for each platform, and when you run the Load page setup
command, Omnis uses the setup appropriate to the platform.

(cid:73)(cid:32) You can check the menu item Arrange>>Show Printer Page Size to see a dotted line

separating each horizontal page on the report.  Omnis calculates this based on the current
printer and report margin settings.

q Record spacing

sets the spacing between Record sections on the printed report in inches or centimeters; ignored unless
Record section has Use record spacing after a record section checked

q Measurements

sets unit for all report measurements (including margins and record spacing above) as inches or
centimeters

q Label reports

turns on repetition of Record sections across the page to do address label reports (see below)
(cid:73)(cid:32) The Record section parameter Start n from the top of previous section determines the

vertical spacing between labels.

q Repeat Factor

the number of record sections to print for each record; setting this to zero suppresses printing of records

while printing subtotals and totals; other values let you print a record multiple times–for example,
printing several address labels for each record

q Print as export format

displays dialog for exporting data to a foreign file format and clears other options; see the section on
Import and Export in Omnis Programming—Commands

(cid:73)(cid:32) If you print the report in one of these export formats, Omnis ignores all record and

subtotal headers, page header and footer, subtotals, and total sections.  Only the
information in the record section of the report format prints.  The selected export format
determines how to delimit the data in the fields.

q Print in high resolution (Hair lines)

prints lines in high resolution

q Print horizontal pages

print the report in landscape mode rather than portrait mode

When you check the labels check box, the dialog displays two more options:

q Labels across page

sets the number of labels across the page; a number between 1 and 99

q Label width

sets the distance from the left edge of one label to the left edge of the next label in the same row

