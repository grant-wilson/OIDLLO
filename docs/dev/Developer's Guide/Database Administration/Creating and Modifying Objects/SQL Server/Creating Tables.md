# SQL Server

SQL Server lets you create these objects:

- Tables
- Views
- Stored Procedures
- Rules
- Defaults
- Triggers

## Creating Tables

Clicking on the Create button for a table displays the Create Table dialog.

Enter the **Table Name** field and choose a storage segment from the **Segment** dropdown list. You can enter a set of columns through the list of columns in the middle of the dialog. This lists the columns with name, data type, length, and null setting. Above the table there is a set of entry fields corresponding to the list fields. You enter new information there and do various things represented by a set of pushbuttons, the results of which appear in the list of columns.

> **Note:** You can't modify the list of columns directly, just select items in it for further work. You must enter all information through the entry fields at the top of the list.

### Adding Columns

To add a column, enter the column details in the entry fields, then click **Add**.

The dialog now displays the new column in the list and highlights it without actually selecting it. **Add** will place the new column at the end of the list. Once you have more than one column, you can select a given column row either by clicking it with the mouse or by moving to it with the **Move** pushbutton underneath the column list on the left (the up arrow moves you up, the down arrow moves you down, and the arrows gray as appropriate to your position in the list). When you select a column, the column fields appear in the entry fields.

> **Note:** If you want to put the column definition in a specific row, select the row before which you want to place the new row, enter the column information, then click on **Insert**.

### Modifying Columns

To change a column, select the column in the list, change it in the entry fields, then click **Replace**.

### Removing Columns

To remove a column, select the column in the list, then click **Remove**.

### Using Omnis File Formats

You can get the initial set of columns from an Omnis file format in the library by checking the **Base on Omnis file format** check box. Checking this box displays a dropdown list of the file formats in all open libraries. If you choose one, the list of suitably translated columns appears in the list of columns.

### Dialog Controls

The series of pushbuttons along the bottom of the window control further options. Before creating the table, only the **Columns** pushbutton in the leftmost group of pushbuttons is valid, and it does nothing (it displays the Columns list, which the window already displays at this point).

The group of pushbuttons on the right control table creation:

- **Show SQL** - Shows the SQL statement you're creating
- **Create** - Creates the table and turns the window into an Alter Table window
- **Cancel** - Doesn't create the table and closes the window