# Form Builder: Joining and Configuring Tables

The Form Builder now displays the Form Builder Key Selection window as above; this time, you are joining the detail table to the master table instead of a lookup table, but the form is the same.

- Select the master and detail key relationship and click on **Make Join**, then click on **OK** when you have joined all the columns

You can add lookup tables to the detail tables just as you did for the master table above. Clicking on the **Joins** pushbutton will display the Key Selection window again for further specification if necessary.

## Specifying the Form

Choosing **Proceed** displays the Select Form Master Fields and Attributes window. A form field is a window field (see below) that corresponds to a column in the underlying tables. This window lets you specify the exact set of form fields based on the master table that you want to see on the form. The pulldown list **Tables used on form** has the master table and all the lookup tables.

- Select a table from the pulldown list

The Form Builder displays all the columns in the table in the **Table Columns** list and displays the key or lookup columns in the **Form Fields** list (you always have to have the key and lookup columns as form fields).

- Double-click on a column in the **Table Columns** list to add it to the **Form Fields** list, or select it and click on the **Add Columns** pushbutton

If you select a form field other than the keys, the **Remove** pushbutton becomes active. You can remove a field from the list by clicking on this pushbutton. Also, the four check boxes become active when you select a form field.

### Required

This option specifies fields that must not be NULL for inserts and updates.

### Editable

This option makes the field an enterable field that the user can change.

### Invisible

This option makes the field invisible on the form so that the user doesn't see it.

### Searchable

This option lets you specify which fields can be part of finds or searches (that is, into which fields you can enter search patterns when finding rows).

You can also add a label for the field by entering text into the **Field label** field. This is the text that appears on the form next to the field.

The **Sort Order** list lets you specify the ordering of the rows when you query.

You can click on the **Clear** pushbutton to remove all the columns from the **Form Fields** list.

## Detail Fields Configuration

Clicking on **Proceed** for master-detail templates displays the Select Form Detail Fields and Attributes window. This is identical in format to the Master Fields window above but lets you choose the fields for the detail tables.

## Form Properties

Clicking on **Proceed** then displays the Form Properties window, which lets you specify the various window characteristics of your form.

### SQL Form Window Format

The **SQL Form Window Format** section lets you specify the library (from a pulldown list of open libraries), format object name, and window title of the form window you want to generate.

- Click on the **Open** pushbutton to open a library if it isn't already open

### Window Attributes

The **Window Attributes** section lets you specify the various window attributes, much as the **Modify >> Window Attributes** menu item does. See the next section for a complete description of window attributes.

### After Generating Options

The **After generating the SQL form** section tells the Form Builder what to do with the window when you generate it. It will:

- Open the new window in design mode (Ctrl/Cmnd-W for runtime mode)
- Open the new window in runtime mode (Ctrl/Cmnd-W for design mode)
- Not open the window at all

- Click on the **Make Form** button to generate the form window

## Form Generation Process

The Form Builder advises you of any library conditions you may want to look at such as color maps or fonts if there are differences between the template library and your library. The Form Builder displays a temperature bar showing the stages of progress in building the form.

After generating the form, the Form Builder asks whether you want to install the SQL error window `W_SQL_Errors` into the library. This is a window designed to display SQL error information in a useful way. If you don't install it, you get the error message text in a simple OK window.

> **Note:** If you are using SQL Server, the Form Builder tells you if you don't have a `STARTUP` menu. If you don't have a `STARTUP` menu, you will get errors because the Shell will not find the error and message handlers `STARTUP/60` and `STARTUP/61`. You will also get a message if you have already defined these two procedures in `STARTUP` as something other than error and message handlers.

The window you create has the standard modeless enter data buttons. The **Next** and **Previous** buttons