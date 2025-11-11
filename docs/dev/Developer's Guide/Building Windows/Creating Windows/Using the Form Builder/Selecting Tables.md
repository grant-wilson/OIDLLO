# Form Templates and Table Selection

## Modal vs. Modeless Forms

Unless you want to experiment with the modal forms for transaction processing, you should stick with the modeless forms, which are much better for everyday use. The modal forms use the old-style Omnis modal commands (`Find`, `Edit`, `Insert`, and so on); see the appendix on Omnis Data Files for more information about these commands. These templates demonstrate some uses for modal processing (enter data mode) in client/server applications, but you will find they add a large amount of complexity to your code and make it much more difficult to adapt the prototypes to your specific purpose.

> **Note:** Blyth does not currently support customizing your templates; hence, this chapter does not document the template structure.

## Viewing Template Descriptions

- Select a template from the list and click on the **Describe** pushbutton

The Form Builder displays the Form Builder Template Description window. This window gives the name of the template and a full description of what it is supposed to do for you.

- If you want to stop building the form, click on **Quit**; otherwise, click on **Proceed** to continue

## Selecting Tables

The first step in building your form is to select the tables from which you want to select columns to display in the form fields. The Master Tables Selection window displays a list of tables (with owners).

### Master Tables

A master table is a table that is the basic table for the form. You can have detail tables and lookup tables driven by the master table.

- Double-click on a table in the list to select it as the master table

The Form Builder displays the Form Builder Primary Key Selection window, prompting you to select the columns that comprise the primary key (see Keys for a definition of key).

- Double-click on the key column or select it and click on **OK**

You may want to get information on the table, add a lookup table, or remove the master table. The **Table Info** pushbutton (or double-clicking on the table in the list) displays the Information window with a complete list of the columns for the table and a specification of the primary key. Click on **Done** to remove the window. The **Remove** pushbutton removes the master table from the list.

### Lookup Tables

A lookup table is a table you join to the query to look up values based on values in the master table. You can translate numeric codes into strings, for example, by linking to a lookup table that relates the numbers to the strings in the lookup table. For example, if you made the `FBOOKINGS` table the master table, you might want to join in the `FAGENTS` table to get the name of the agent instead of the numeric identifier `B_AG_ID`.

The Form Builder builds a lookup table into the query with a relational join.

- Select the lookup table in the list of tables and click on the **Add Lookup Table** pushbutton, which the Form Builder makes active when you select the table

The Form Builder then displays the Form Builder Key Selection window that lets you build a join clause relating the master table to the lookup table. This window displays two lists of columns, one for the lookup table on the left and one for the master table on the right.

- Select the columns to match between the two tables and press the **Make Join** pushbutton

The join expression appears in the **Joins** field at the top of the window. You can add more expressions by selecting other columns for a multiple-column join expression.

The **Delete Join** and **Delete All** pushbuttons delete a specific expression or all of the expressions in the **Joins** field, respectively.

- Click on **Cancel** to cancel building the lookup table or on **OK** to finish building it

You can add as many lookup tables as you like. Each one appears in the form tables list indented under the master table.

- Click on **Quit** to quit building the form, **Back** to go back to the previous step, or **Proceed** to continue building the form

> **Note:** These navigational choices appear on all the following windows.

### Detail Tables

If you choose a template that has detail records as well as master records, the Form Builder now displays the Form Builder Detail Tables window. This lets you enter one or more detail tables that you will link to the master table. When you query master data, the form will automatically retrieve the details for each master row.

- Select a detail table and click on **Add Detail**

As above, the Form Builder displays the Form Builder Primary Key Selection window.

- Select the columns for the primary key of the detail table and click **OK**