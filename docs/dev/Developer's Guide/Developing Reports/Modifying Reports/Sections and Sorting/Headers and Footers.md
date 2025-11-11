# Report Sections

The menu item **Check sections** on the **Modify** menu checks the report headings for problems. If there are errors in the section headings such as a missing record section or end of report marker or duplicate section headers, Omnis will describe the problem for you.

## Record and End of Report Sections

There are two sections you must have in each report: **Record** and **End of report**. `Record` indicates the start of the display of records, and `End of report` indicates the end of the report.

## Headers and Footers

The **Report heading** section defines the area at the start of the report, which prints only once. You use this to create a report title page. If the page number `#P` appears in this section, page numbering starts from page one; otherwise, page one is the page following the Report heading section, letting you create an unnumbered title page.

The **Page header** section defines an area at the top of each page below the top margin.

The **Page footer** section defines the area at the bottom of each page, above the bottom margin. The height of the section is the distance between the Page footer section marker and the next section marker. A check box option in the tool box of attributes (see below) lets you suppress the footer for the first page.

### Parameters Dialog

The **Parameters** dialog, which you access through the **Modify > Parameters** menu item or the pushbutton on the tool palette, lets you set the margins for the report.