# Creating and Modifying Synonyms

An ORACLE synonym is a name you give to a SQL object.

## Creating a Synonym

To create a synonym:

1. Select the Synonyms line in the object window
2. Click on the **Create Object** pushbutton

This displays the Create Synonym window.

### Configure Synonym Settings

- Enter the synonym name in the **Synonym Name** field
- Check **Public** if you want a public synonym
- Choose the kind of object for which you want to create the synonym by clicking on one of the series of radio buttons (the list is different for ORACLE version 6 and ORACLE7)
- Choose one of the objects from the list that the window displays when you choose the kind of object, then edit the object name if necessary

### Finalize Creation

Use the **Show SQL** pushbutton to display the `CREATE SYNONYM` statement. When you have defined your synonym:

- Click on the **Create** pushbutton to create your synonym and close the window, or
- Click on **Cancel** to close the window without creating the synonym

## Modifying a Synonym

To modify the synonym, double-click on the name of the synonym in the object window. The Alter Synonym window is very similar to the Create Synonym window above. It has additional radio buttons that let you update or create a new synonym (change the name if you choose the latter).