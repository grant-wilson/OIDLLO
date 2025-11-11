# Modifying Tables

You can also access this dialog by clicking on the **Modify** pushbutton on the SQL Object Browser toolbar if you have the table you want to modify selected.

The columns list behaves in the same way as the one for Create Table, but you are now altering the table definition, not creating a new table.

> **Note:** The **Update** pushbutton may appear in place of the **Replace** pushbutton. This indicates changes to the rule and default fields, which require a separate SQL statement. The update happens immediately and you cannot undo it.

## Creating Indexes

The **Indexes** pushbutton displays an indexes list in place of the columns list. Enter the **Index Name** field to name the index and specify the appropriate type, storage segment, and fill factor for the index in their respective fields. The dropdown list under the entry fields lets you choose the columns to index from the list; just check the check box in the list line that you want to include in the list of indexed columns. See the SQL Server documentation for more information on the options for ignoring duplicate keys and rows. You can also select the check box to **Update statistics** when creating indexes.

When you've selected all the options:

- Create the index by clicking on the **Create** pushbutton
- You can cancel the operation by clicking on the **Finish** pushbutton
- To drop an index already created, select the index in the list and click on the **Drop** pushbutton