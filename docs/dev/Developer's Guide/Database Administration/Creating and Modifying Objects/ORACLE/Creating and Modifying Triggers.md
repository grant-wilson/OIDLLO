# Creating and Modifying Triggers

An ORACLE trigger is a procedure that the server executes when some event happens to a table.

## Creating a Trigger

To create a trigger:

1. Select the **Triggers** line in the object window
2. Click on the **Create Object** pushbutton to display the Create Trigger window

### Define Trigger Properties

- Enter the trigger name in the **Trigger Name** field
- Enter the table name in the **On Table** field
- Choose the **Before** or **After** radio button for Before and After action events
- Choose the **Delete**, **Insert**, or **Update** event
- Choose whether to trigger the procedure for each row processed

### Complete the Creation

Use the **Show SQL** pushbutton to display the `CREATE TRIGGER` statement. 

When you have defined your trigger:

- Click on the **Create** pushbutton to create your trigger and close the window, or
- Click on **Cancel** to close the window without creating the trigger

## Modifying a Trigger

To modify the trigger, double-click on the name of the trigger in the object window. The Alter Trigger window is very similar to the Alter View window.