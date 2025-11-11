# Graphics and Pictures

As for windows, you can use the four graphics tools to draw variations on rectangles, rounded rectangles, ovals, and lines. You can paste pictures into sections as well, just as for windows. You use the picture tool to move and size pictures. See Building Windows for more information.

You can create graphics and pictures that span sections because the length of the text and fields in the section define the end of a section. Omnis locks the top left-hand corner of the graphic or picture to the line on the report where you drew or pasted it, but if you use differently sized fonts in the text and field objects next to it, the bottom of the graphic will not necessarily line up when you print the report.

See Building Windows for details on using the Arrange menu to align graphics on a grid.

# Report Parameters

You can set several options as report parameters through the Parameters dialog. To display this dialog:

- Select the **Modify >> Parameters** option when you have a report design window open

or

- Click on the **Report Parameters** pushbutton on the Format Browser tool bar

The report object is separate from the report parameters, so you can use the same format to produce reports with varied margins, spacing, and other specific attributes. You can also set all the parameters through various commands such as `Set report parameters`, discussed further below under printing.

## Margins

Sets the left, top, and bottom margins in inches or centimeters.

## Page Setup

Displays the printer driver Page Setup dialog.

**Note:** The command `Load page setup` takes the settings for the current report and uses them for subsequent reports. When creating reports for use on both Macintosh and Windows, you can load a page setup once for each platform, and when you run the `Load page setup` command, Omnis uses the setup appropriate to the platform.

**Tip:** You can check the menu item **Arrange >> Show Printer Page Size** to see a dotted line separating each horizontal page on the report. Omnis calculates this based on the current printer and report margin settings.

## Record Spacing

Sets the spacing between Record sections on the printed report in inches or centimeters. This is ignored unless the Record section has **Use record spacing after a record section** checked.

## Measurements

Sets the unit for all report measurements (including margins and record spacing above) as inches or centimeters.

## Label Reports

Turns on repetition of Record sections across the page to do address label reports (see below).

**Tip:** The Record section parameter **Start n from the top of previous section** determines the vertical spacing between labels.

## Repeat Factor

The number of record sections to print for each record. Setting this to zero suppresses printing of records while printing subtotals and totals. Other values let you print a record multiple times—for example, printing several address labels for each record.

## Print as Export Format

Displays dialog for exporting data to a foreign file format and clears other options. See the section on Import and Export in Omnis Programming—Commands.

**Tip:** If you print the report in one of these export formats, Omnis ignores all record and subtotal headers, page header and footer, subtotals, and total sections. Only the information in the record section of the report format prints. The selected export format determines how to delimit the data in the fields.

## Print in High Resolution (Hair Lines)

Prints lines in high resolution.

## Print Horizontal Pages

Print the report in landscape mode rather than portrait mode.

### Label-Specific Options

When you check the **labels** check box, the dialog displays two more options:

#### Labels Across Page

Sets the number of labels across the page; a number between 1 and 99.

#### Label Width

Sets the distance from the left edge of one label to the left edge of the next label in the same row.