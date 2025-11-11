# Modifying a File Format

To modify a file format:

- Double-click on the file format name in the object list in the Format Browser

**or**

- Click on the **Edit File Format** button in the Format Browser toolbar

## The File Format Design Window

The file format design window lets you define fields in the format. It has a field list area, an index list area (not used for client/server applications), and a field toolbox. The main element in the toolbox is the data type; see Omnis Programming—Data Structure for complete details on data types for Omnis fields and variables.

### Creating a Field

To create a field:

1. Click on the line of the field list on which you want to create a field
2. Click in the **Field Name** box and enter the name of the field
3. Select a type from the **Field Type** dropdown list
4. Select the subtype for the field in the other dropdown list, which will have a field name appropriate to the type you choose in the **Field Type** list, or enter the **Max Length** of the text field if you have chosen the character type or the national type
5. Click in the description box and type a short description, which helps you to remember the uses of the field
6. Click on the next line of the field list (or press `Ctrl/Cmnd-N`) and repeat the process for each new field in the record

Omnis saves the field definition automatically when you close the design window. Alternatively, you can select **Modify > Save** to save the format object immediately.

> **Note:** The other fields in the toolbox are irrelevant for client/server applications, as they apply only to Omnis data files. See the Omnis Data Files appendix for the use of those options.

> **Note:** The **Index Options** button toggles with a second toolbox screen with various indexing options; get back to the main screen by pressing the **Field Options** button that appears in the index options toolbox.