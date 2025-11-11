# Creating and Modifying Stored Procedures and Functions

An ORACLE7 stored procedure is a procedure with parameters and a block of PL/SQL code stored on the server. A function is a stored procedure that returns a value. When you call the procedure, the server executes it.

## Creating a Stored Procedure

To create a stored procedure:

1. Select the **Stored Procedures** line in the object window
2. Click on the **Create Object** pushbutton

This displays the Create Stored Procedure window.

### Procedure Configuration

- Enter the procedure name in the **Procedure Name** field

### Parameters

The next part of the window is a list of parameters, which are fields with data types and default values. The entry fields and pushbuttons in this part of the window are very similar to the Create Table window column list.

- The **Default Value** field lets you enter a value to pass by default
- The **Output?** field lets you return values through the arguments you pass in

See the SQL Server documentation on stored procedures for details.

### PL/SQL Body

You create the PL/SQL body of the procedure in the text field below the list of parameters. You can use the **Tables & Views** lists to drag and drop columns into your code; otherwise, you enter the code directly into the text field. 

**Note:** The window does not check your PL/SQL syntax.

You can click on the **Show SQL** pushbutton to display the SQL statement that will create the stored procedure.

### Finalizing the Procedure

When you have defined your procedure:

- Click on the **Create** pushbutton to create your procedure and close the window, or
- Click on **Cancel** to close the window without creating the procedure

## Modifying a Stored Procedure

To modify a stored procedure, double-click on the name of the procedure in the object window. The Alter Stored Procedure window is very similar to the Alter View window.