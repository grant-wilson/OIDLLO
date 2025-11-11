# Creating Stored Procedures

Enter the procedure name in the **Procedure Name** field.

## Parameters

The next part of the window is a list of parameters, which are fields with data types and default values. The entry fields and pushbuttons in this part of the window are very similar to the Create Table window column list. 

- The **Default Value** field lets you enter a value to pass by default
- The **Output?** field lets you return values through the arguments you pass in

See the SQL Server documentation on stored procedures for details.

## Defining the Procedure Body

You create the PL/SQL body of the procedure in the text field below the list of parameters. You can use the **Tables & Views** lists to drag and drop columns into your code; otherwise, you enter the code directly into the text field. The window does not check your PL/SQL syntax. 

You can click on the **Show SQL** pushbutton to display the SQL statement that will create the stored procedure.

## Creating the Procedure

When you have defined your procedure:

- Click on the **Create** pushbutton to create your procedure and close the window, or
- Click on **Cancel** to close the window without creating the procedure

## Modifying Stored Procedures

To modify the stored procedure, double-click on the name of the procedure in the object window. The **Alter Stored Procedure** window is very similar to the Alter View window.

# Creating and Modifying Triggers

An ORACLE trigger is a procedure that the server executes when some event happens to a table.

To create a trigger:

1. Select the **Triggers** line in the object window
2. Click on the **Create Object** pushbutton

This displays the **Create Trigger** window.