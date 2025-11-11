# Creating Keys

The **Keys** pushbutton lets you define the primary and foreign keys for the table. You choose which kind of key you are specifying from the **Key Type** dropdown list, then (for foreign keys) the related table (**Primary Table**), then the **Columns in Key** from a dropdown list similar to the list of columns for an index above.

# Creating Views

Creating a SQL view in SQL Server means building the SQL `CREATE VIEW` statement that creates the view. This statement consists of a view name, a list of SQL expressions defining the columns of the view, a list of tables from which to select data, and a `WHERE` clause that filters the results of the query. The SQL Object Browser gives you some tools to create this statement through the Create View window it displays when you click on the **Create Object** pushbutton in the tool bar.

## Defining the View Name

- Enter the name of the view in the **View Name** field

## Adding Tables to the View

Next, display all the tables for the query in the central area of the window:

- Click on the **Add Table** pushbutton and pick up to two tables in the list of tables that appears, then click on the **Select** button

The tables appear in their own scrollable list fields. You can add up to four tables as you want by clicking on **Add Table** again. You can pick the same table more than once; the window displays the same list of columns and puts a table alias (a letter) in the upper right corner of the table list. You can remove any table by selecting it and clicking on the **Remove Table** pushbutton.

## Joining Tables

The next step is to join the tables. You can use drag-and-drop to link a column in one table list to another table list:

- Click on a column in one table, release the mouse, and click again, holding down the mouse button

The dragging hand appears.

- Drag the column over the column in another table to which you want to join the column and release the mouse

A line joining the two columns displays in the window. You can remove this line by selecting it and clicking the **Un-Join** pushbutton.

## Create View Window Pushbuttons

The pushbuttons at the bottom of the screen perform a similar function to the ones in the Create Table window:

- **Tables** - displays the table window
- **Columns** - displays a column list for selecting columns for the view
- **Filter** - displays a screen that lets you enter a `WHERE` clause
- **Create** - creates the view
- **Cancel** - cancels the Create Object action
- **Show SQL** - displays the `CREATE VIEW` statement you are building

## Selecting Columns

Clicking on the **Columns** pushbutton displays the columns list. This list is similar in operation to the one you use to create tables (above). The two fields in the list are the **Column Alias** (the name in the view as opposed to the name in the source table) and the **Column Descriptor**. This latter field is a combo box that lets you pull down a column name, then edit the result into a SQL expression (valid in SYBASE Transact-SQL syntax, which this window doesn't check). The view will display the result of the expression when you execute a query on it.

## Defining the Filter

Clicking on the **Filter** pushbutton displays the filter window that lets you define the `WHERE` clause. This lets you build a limited form of `WHERE` clause as a series of simple relational comparisons.

To add a comparison term to the list:

- Choose the table from the **Tables and Views** field, choose the column from the **Columns** field, choose the operator from the **Operator** field, and enter the expression into the **Comparison Value** field, then click on the **Add** pushbutton

This adds the comparison expression to the list using an `AND` logical operator, which appears in the right-hand column of the list.

The **Insert**, **Replace**, **Remove**, and **Move** pushbuttons behave as their counterparts do in the Create Table window.

### Grouping Expressions

There are a couple of special pushbuttons in this window that give you some control over the SQL: **Group** and **Ungroup**. Grouping a series of expressions encloses them in parentheses in standard SQL syntax. To group two or more lines in the list:

- Select the lines you want to group, then click on the **Group** pushbutton

Parentheses appear in the left- and right-hand columns to show the group.

### Using OR Operators

If you want any particular logical operator to be `OR` instead of `AND`:

- Option-click/Alt-click on the `AND`

The `AND` becomes `OR`.

## Creating the View

When you have finished entering all the parts of the view definition:

- Click on **Create** to create the view

The Object Browser will create the view and close the Create View window.

> **Note:** Every view must have at least one table and one column, though you don't need a `WHERE` clause. If you don't choose at least one table and column, **Create** gives you a SQL error. Looking at the SQL using **Show SQL**, you will see that the SQL statement is missing something required.