# Export Data Utility

If you have any doubts about the fields stored in the export file, load the file into Notepad (or an equivalent text editor) and check it first - each line represents one field.

Long character fields are exported but control characters are replaced by spaces.

The Omnis data transfer export format is designed to allow Omnis users to export data of all types including pictures, long character fields and character fields that include control characters.

If the data file should become corrupt because of bad media or similar hardware faults, data should be exported in this format and re-imported to a new data file.

## Using the Export Data Utility

To export data using the Utilities menu:

1. Install Utilities by selecting **File >> Menus >> Utilities Menu**
2. Select the **Export Data** menu item from the Utilities menu

The Export data menu is installed automatically on the menu bar.

You are presented with the following dialog:

- Click on the required export format in the left-hand list
- Click in the **Select using search** box if you have defined a search format to filter out certain records
- Select the main file by entering its name in the box provided

### Constructing a Field List

Construct a list of fields in any one of the following ways:

#### Method 1: Load Fields From File Format

Select the **Load Fields From File Format** item from the Export data menu and then select a file format in the box provided.

#### Method 2: Load Fields From Report

Select the **Load Fields From Report** item from the Export data menu and then select a report in the dialog box provided. Fields from the report are loaded according to the order in which they are defined in the record section of the selected report. Field ordering on the report is from left to right and top to bottom.

#### Method 3: Manual Field List Construction

Construct a field list line-by-line by first selecting a line with the mouse and then entering a field name in the **Name** box. The **Field names** window can be used to enter individual field names.

> **Note:** The fields can be any fields from the specified main file and from any files connected to the main file.

If you construct the list by choosing the **Load Fields From File Format** item in the Export data menu, the sequence number or first indexed field is placed first in the list automatically.

### Selecting an Index Field

- Select a field in the list that is to be used as the index order for the records and click in the **Index field** check box

> **Note:** If you have used method 1 or 2 to construct the list, Omnis will have chosen a suitable index and placed an asterisk next to the field entry.

### Starting the Export

- Click on the **Start** pushbutton

You are presented with a standard dialog into which the export file name is entered. The following screenshots show how it appears in Windows and on the Macintosh respectively:

- Type in a file name in the dialog box and click on **OK**

> **Note:** The DOS file name extension is `.DIF` for Dif files, `.DBF` for dBase files and `.WKS` for Lotus; all the others should be `.TXT`.

Omnis reads the data file in the order specified by the selected index field and writes the fields to the selected file.

## Export Data Menu Options

Menu options for inserting, deleting and clearing fields from the field list are available in the Export data menu.

### Insert Field

Inserts an empty space in the field list at the selected position; all field names in the list after the selected position are moved down.

### Delete Field

Deletes the field name in the list at the selected position; all field names in the list after the selected position are moved up.

### Clear Fields

Clears all field names from the field list.