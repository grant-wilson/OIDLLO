# Page Footer and End of Report Sections

The **End of report** section has no attributes. The **Page footer** section has only a single checkbox that lets you suppress printing on the first page of the report, as noted above.

## Page Mode

All sections except for **Report heading**, **Page header**, **Page footer**, and **End of report** let you set the Page mode by choosing one of the following alternatives:

### Always start new page

Put a page break before starting this section.

### Start new page if less than [value] ins available

Put a page break before starting this section if there is not the required amount of space left on the current page.

If you choose neither of these alternatives, the report has no pagination.

> **Note:** You can use the **Modify >> Parameters** menu item to set the measurement as inches or centimeters using the Parameters dialog. The measurements apply to all measurements in the report. Omnis actually works with units that are 1/72 of an inch; therefore, it may round exact numbers in centimeters or inches to the next real unit (1 cm becomes .99 cm, for example).