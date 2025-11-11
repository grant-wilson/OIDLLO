# Altering Views

The Alter View window displays the `CREATE VIEW` statement and lets you change it directly as text, then reexecute it to recreate the view. Although this window isn't as helpful as the Create View window, it does provide some aids by listing the tables and columns, letting you drag them into the SQL statement.

When the `CREATE VIEW` statement reflects your changes, you can choose whether to update the old view or save the view as a new view by clicking on the radio buttons at the bottom of the window. The **Update current view** choice will delete the view, then recreate it with the new `CREATE VIEW` statement. The **Save as new view** choice will execute the `CREATE VIEW` statement directly.

> **Note:** If you use **Save as new view**, you must change the name of the view in the `CREATE VIEW` statement or you will get a syntax error.

- To modify the view, click on **Create**; to stop modifying and close the window, click on **Cancel**

---

# Creating and Modifying Synonyms

An ORACLE synonym is a name you give to a SQL object.

## Creating a Synonym

To create a synonym, select the **Synonyms** line in the object window and click on the **Create Object** pushbutton. This displays the Create Synonym window.

- Enter the synonym name in the **Synonym Name** field and check **Public** if you want a public synonym
- Choose the kind of object for which you want to create the synonym by clicking on one of the series of radio buttons (the list is different for ORACLE version 6 and ORACLE7)
- Choose one of the objects from the list that the window displays when you choose the kind of object, then edit the object name if necessary

Use the **Show SQL** pushbutton to display the `CREATE SYNONYM` statement. When you have defined your synonym:

- Click on the **Create** pushbutton to create your synonym and close the window or click on **Cancel** to close the window without creating the synonym

## Modifying a Synonym

To modify the synonym, double-click on the name of the synonym in the object window. The Alter Synonym window is very similar to the Create Synonym window above. It has additional radio buttons that let you update or create a new synonym (change the name if you choose the latter).

---

# Creating and Modifying Sequences

An ORACLE sequence is a sequential number generator that lets you generate a series of numbers to use, for example, as row identifiers.

## Creating a Sequence

To create a sequence, select the **Sequences** line in the object window and click on the **Create Object** pushbutton. This displays the Create Sequence window.

- Enter the sequence name in the **Sequence Name** field
- Specify the starting value, the increment/decrement value, the maximum value, and the cache size value and choose whether to generate in order of request (see the ORACLE documentation for what all these mean)

Use the **Show SQL** pushbutton to display the `CREATE SEQUENCE` statement. When you have defined your sequence:

- Click on the **Create** pushbutton to create your sequence and close the window or click on **Cancel** to close the window without creating the sequence

## Modifying a Sequence

To modify the sequence, double-click on the name of the sequence in the object window. The Alter Sequence window is similar to the Create Sequence window above. It has additional radio buttons that let you update or create a new sequence (change the name if you choose the latter). It also changes the **Starting Value** to **Last Value**.

---

# Creating and Modifying Tablespaces

An ORACLE tablespace is an object that defines the storage space for a table and its indexes.

## Creating a Tablespace

To create a tablespace, select the **Tablespaces** line in the object window and click on the **Create Object** pushbutton. This displays the Create Tablespace window. See your ORACLE documentation of the `CREATE TABLESPACE` command for details on the options.

- Enter the tablespace name in the **Tablespace Name** field
- Set the various values and options
- Enter the names of any optional data files for the table space (use the **Remove** button to remove them)

Use the **Show SQL** pushbutton to display the `CREATE TABLESPACE` statement. When you have defined your tablespace:

- Click on the **Create** pushbutton to create your tablespace and close the window or click on **Cancel** to close the window without creating the tablespace

## Modifying a Tablespace

To modify the tablespace, double-click on the name of the tablespace in the object window. The Alter Tablespace window is very similar to the Create Tablespace window above.

---

# Creating and Modifying Stored Procedures and Functions

An ORACLE7 stored procedure is a procedure with parameters and a block of PL/SQL code stored on the server. A function is a stored procedure that returns a value. When you call the procedure, the server executes it.

## Creating a Stored Procedure

To create a stored procedure, select the **Stored Procedures** line in the object window and click on the **Create Object** pushbutton. This displays the Create Stored Procedure window.

- Enter the procedure name in the **Procedure Name** field

The next part of the window is a list of parameters, which are fields with data types and default values. The entry fields and pushbuttons in this part of the window are very similar to the Create Table window column list. The **Default Value** field lets you enter a value to pass by default, and the **Output?** field lets you return values through the arguments you pass in. See the SQL Server documentation on stored procedures for details.

You create the PL/SQL body of the procedure in the text field below the list of parameters. You can use the **Tables & Views** lists to drag and drop columns into your code; otherwise, you enter the code directly into the text field. The window does not check your PL/SQL syntax. You can click on the **Show SQL** pushbutton to display the SQL statement that will create the stored procedure.

When you have defined your procedure:

- Click on the **Create** pushbutton to create your procedure and close the window or click on **Cancel** to close the window without creating the procedure

## Modifying a Stored Procedure

To modify the stored procedure, double-click on the name of the procedure in the object window. The Alter Stored Procedure window is very similar to the Alter View window above.

---

# Creating and Modifying Triggers

An ORACLE trigger is a procedure that the server executes when some event happens to a table.

## Creating a Trigger

To create a trigger, select the **Triggers** line in the object window and click on the **Create Object** pushbutton. This displays the Create Trigger window.

- Enter the trigger name in the **Trigger Name** field and the table name in the **On Table** field
- Choose the **Before** or **After** radio button for Before and After action events
- Choose the **Delete**, **Insert**, or **Update** event
- Choose whether to trigger the procedure for each row processed

Use the **Show SQL** pushbutton to display the `CREATE TRIGGER` statement. When you have defined your trigger:

- Click on the **Create** pushbutton to create your trigger and close the window or click on **Cancel** to close the window without creating the trigger

## Modifying a Trigger

To modify the trigger, double-click on the name of the trigger in the object window. The Alter Trigger window is very similar to the Alter View window above.