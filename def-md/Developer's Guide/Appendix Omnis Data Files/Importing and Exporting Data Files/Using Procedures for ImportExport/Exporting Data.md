Exporting Data
Before you can export data using a procedure, you must define a report format in which all the fields to be
exported are included.  This can be quickly achieved as follows:
•  Create a new report using the Format Browser option in the Design menu
•  Select the Create Multiple Fields option in the Modify report menu
•  Enter the first and final fields required by selecting first a file and then the fields from the Field names

window

•  Select the Packed radio button and click on OK

The resulting report contains just a record section in which the fields are stored one after another.
•  Select the Parameters item from the Modify report menu
•  Check the Print as export format box
•  Select one of the export formats by clicking on a line in the format list
•  Click OK and close the Report format window

If this report is printed to either a port or a file, the fields defined in the report are exported in the selected
export format. Text-based formats (not dBase, Omnis, or Lotus) can also be exported to the clipboard from
where they can be examined or pasted into other applications.

The report can be printed by selecting it in the Format Browser or by writing a procedure:

Set main file {FPorders}

Set report name R_ExportPacked

Send to file

Set print file name {exp.dif}

Print report

Close print file

If the print file is not closed, further exported data is appended to the end of the file.

Records can be printed one-by-one, allowing further data processing to take place as each one is read into
the current record buffer.  This example allows the user to select a search format and then asks for
verification before exporting each record.  It is used to generate a comma-delimited text file for a mail
merge.

Set main file {FPorders}

Set report name R_ExportPacked

Send to file

Set print file name {exp_com.txt}

Prompt for search format

Prepare for print

Find first on PO_SUPPLIERCODE (Use search) (Exact match)

While flag true

Yes/No message {Export record for

[PO_SUPPLIERCODE]?}

If flag true

Print record

End If

Next (Use search)

End While

End print

Close print file

