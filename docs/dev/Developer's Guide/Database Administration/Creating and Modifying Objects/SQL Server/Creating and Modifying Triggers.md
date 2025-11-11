# Altering Views

The Alter View window displays the `CREATE VIEW` statement and lets you change it directly as text, then reexecute it to recreate the view. Although this window isn't as helpful as the Create View window, it does provide some aids by listing the tables and columns, letting you drag them into the SQL statement.

When the `CREATE VIEW` statement reflects your changes, you can choose whether to update the old view or save the view as a new view by clicking on the radio buttons at the bottom of the window. The **Update current view** choice will delete the view, then recreate it with the new `CREATE VIEW` statement. The **Save as new view** choice will execute the `CREATE VIEW` statement directly.

> **Note:** If you use **Save as new view**, you must change the name of the view in the `CREATE VIEW` statement or you will get a syntax error.

- To modify the view, click on **Create**; to stop modifying and close the window, click on **Cancel**

# Creating and Modifying Synonyms

An ORACLE synonym is a name you give to a SQL object.

## Creating a Synonym

To create a synonym, select the Synonyms line in the object window and click on the **Create Object** pushbutton. This displays the Create Synonym window.

- Enter the synonym name in the **Synonym Name** field and check **Public** if you want a public synonym
- Choose the kind of object for which you want to create the synonym by clicking on one of the series of radio buttons (the list is different for ORACLE version 6 and ORACLE7)
- Choose one of the objects from the list that the window displays when you choose the kind of object, then edit the object name if necessary

Use the **Show SQL** pushbutton to display the `CREATE SYNONYM` statement. When you have defined your synonym:

- Click on the **Create** pushbutton to create your synonym and close the window or click on **Cancel** to close the window without creating the synonym

## Modifying a Synonym

To modify the synonym, double-click on the name of the synonym in the object window. The Alter Synonym window is very similar to the Create Synonym window above. It has additional radio buttons that let you update or create a new synonym (change the name if you choose the latter).

# Creating and Modifying Sequences

An ORACLE sequence is a sequential number generator that lets you generate a series of numbers to use, for example, as row identifiers.

## Creating a Sequence

To create a sequence, select the Sequences line in the object window and click on the **Create Object** pushbutton. This displays the Create Sequence window.

- Enter the sequence name in the **Sequence Name** field
- Specify the starting value, the increment/decrement value, the maximum value, and the cache size value and choose whether to generate in order of request (see the ORACLE documentation for what all these mean)

Use the **Show SQL** pushbutton to display the `CREATE SEQUENCE` statement. When you have defined your sequence: