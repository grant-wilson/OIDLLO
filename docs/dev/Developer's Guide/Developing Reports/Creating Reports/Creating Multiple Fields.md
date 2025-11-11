# Creating Reports

The report object specifies the appearance of the fields and other objects in the report. Each report object contains a Record section printed once for each record, similar to the table field described in Chapter 3. You can place fields, text, and graphics anywhere within the report object to determine the layout for printing. Other sections in the report object set up headings, subtotals, and totals. These, together with the Record section, provide the complete specification for the printed output.

You can create a report from scratch by clicking the Report pushbutton in the Workbench to create the new report, or you can build an initial report object from file formats.

> **Note:** You can prototype a report based on an Omnis data file with the **Tools > Prototype > Report Format** menu item. See the Omnis Data Files appendix for more information.

## Creating Multiple Fields

As well as the prototyping tool, you can build reports quickly using a utility available through the Modify menu. Choosing the **Create Multiple Fields** item from the Modify menu instantly creates a report from a set of fields using the Create multiple fields dialog.

This dialog specifies the first and last fields and the positioning of the fields. You enter the field names using the Field Names window (F9/Cmnd-9); the multiple fields are all fields between the first and last fields using the ordering in the Field Names window.

### Field Positioning Options

You can position the fields in one of three ways:

**Horizontal**

The column descriptions in the Page header section are text objects with the field names as their text. The command creates the Page header, Record, and Totals sections as well as the End of report section.

**Vertical**

The fields in the first column of the Record section are text objects with the field names as their text.

**Packed**

The packed format is only really useful for producing export files, since the report field lengths are truncated and there are no headings. No truncation of field values occurs when you print data to an export file.