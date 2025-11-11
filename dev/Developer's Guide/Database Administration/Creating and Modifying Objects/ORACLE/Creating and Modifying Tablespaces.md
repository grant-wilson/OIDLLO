# Creating and Modifying Tablespaces

An ORACLE tablespace is an object that defines the storage space for a table and its indexes.

## Creating a Tablespace

To create a tablespace:

1. Select the Tablespaces line in the object window
2. Click on the **Create Object** pushbutton

This displays the Create Tablespace window. See your ORACLE documentation of the `CREATE TABLESPACE` command for details on the options.

### Configuration Steps

- Enter the tablespace name in the **Tablespace Name** field
- Set the various values and options
- Enter the names of any optional data files for the tablespace (use the **Remove** button to remove them)

### Creating the Tablespace

Use the **Show SQL** pushbutton to display the `CREATE TABLESPACE` statement. When you have defined your tablespace:

- Click on the **Create** pushbutton to create your tablespace and close the window, or
- Click on **Cancel** to close the window without creating the tablespace

## Modifying a Tablespace

To modify a tablespace, double-click on the name of the tablespace in the object window. The Alter Tablespace window is very similar to the Create Tablespace window.