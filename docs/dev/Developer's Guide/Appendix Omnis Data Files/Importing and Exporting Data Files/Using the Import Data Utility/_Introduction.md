# Exporting with Search Formats

The records to be exported can be selected by using a search format. The **Select Search** item in the Export data menu allows you to create, modify, select and clear the current search. Make sure that you click on the **Accept** button in the dialog box to set your required search format as the current search. The dialog box provides all the facilities for manipulating the search formats without the need to install and use the Design menu that may not be available in a finished Omnis library.

# Using the Import Data Utility

The **Import Data** menu item allows data to be imported into an Omnis data file from an import file. The import format must be from one of a number of standard file formats, e.g. Dif, dBase DBF, Lotus WKS, delimited ASCII files and Omnis data transfer.

## Importing Data

1. Select the **Import Data** item from the Utilities menu

   Omnis displays the Select import format dialog.

2. Select an import file format and click on **OK**

   You are presented with a standard dialog in which you select the file to be imported.

3. Select a file name from the list provided in the dialog box and click on **OK**

   > **Note:** Omnis will attempt to list the files in the current directory that match the format selected.

Once the file name is selected, the Import data menu (which provides you with options for inserting, deleting and clearing fields in the list) is installed and the Import data window is displayed.

## Field Mapping

If a Dif or Omnis data transfer file is chosen, the header block in the file is read and the field names entered in the field list automatically. The list can be altered if the field values are to be stored in a different set of fields.

The fields in the export file will be read into the Omnis fields in the order in which they are stored in the file. It is, therefore, essential that the field list you specify corresponds with that of the incoming data. If a line in the list is left blank, that data field will be lost, and if there are too many fields in the list, the extra ones are left empty.