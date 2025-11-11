# Altering Views

The Alter View window displays the `CREATE VIEW` statement and lets you change it directly as text, then reexecute it to recreate the view. Although this window isn't as helpful as the Create View window, it does provide some aids by listing the tables and columns, letting you drag them into the SQL statement.

When the `CREATE VIEW` statement reflects your changes, you can choose whether to update the old view or save the view as a new view by clicking on the radio buttons at the bottom of the window. The **Update current view** choice will delete the view, then recreate it with the new `CREATE VIEW` statement. The **Save as new view** choice will execute the `CREATE VIEW` statement directly.

> **Note:** If you use **Save as new view**, you must change the name of the view in the `CREATE VIEW` statement or you will get a syntax error.

- To modify the view, click on **Modify**
- To stop modifying and close the window, click on **Cancel**

# Creating and Modifying Stored Procedures

A SQL Server stored procedure is a parameterized procedure that resides on the SQL Server. You call it from your client application, supplying arguments that match the parameters, and the server executes the procedure.

Every stored procedure needs a name and a procedure body. It can also have a set of parameters.

## Creating a Stored Procedure

To create a stored procedure, select the **Stored Procedures** line in the object window and click on the **Create Object** pushbutton. This displays the Create Stored Procedure window.

- Enter the procedure name in the **Procedure Name** field

You can check the **Recompile with each execution** option to have SQL Server recompile the procedure every time it executes. See the SQL Server documentation for more information.

### Parameters

The next part of the window is a list of parameters, which are fields with data types and default values. The entry fields and pushbuttons in this part of the window are very similar to the Create Table window column list. The **Default Value** field lets you enter a value to pass by default, and the **Output?** field lets you return values through the arguments you pass in. See the SQL Server documentation on stored procedures for details.

### Procedure Body

You create the body of the procedure in the text field below the list of parameters. You can use the **Tables & Views** lists to drag and drop columns into your code; otherwise, you enter the code directly into the text field. The window does not check your APT SQL syntax. You can click on the **Show SQL** pushbutton to display the SQL statement that will create the stored procedure.

When you have defined your procedure:

- Click on the **Create** pushbutton to create your procedure and close the window
- Click on **Cancel** to close the window without creating the procedure

## Modifying a Stored Procedure

To modify the stored procedure, double-click on the name of the procedure in the object window. The Alter Stored Procedure window is very similar to the Alter View window above.