# Creating and Modifying Rules in SQL Server

A SQL Server rule is a special object stored on the server that you can bind to one or more columns using the Alter Table window. The rule enforces integrity constraints on the column values. See the SQL Server documentation for more information on rules.

## Creating a Rule

To create a rule, select the Rules line in the object window and click on the **Create Object** pushbutton. This displays the Create Rule window.

1. Enter the rule name in the **Rule Name** field
2. Enter the parameter name in the **Parameter** field

> **Note:** The parameter is the symbolic name for the column. Since you can associate a rule with more than one column, you can name the parameter anything. When you bind the rule to the column, the column name takes the place of the parameter.

When you have defined your rule:

- Click on the **Create** pushbutton to create your rule and close the window, or
- Click on **Cancel** to close the window without creating the rule

## Modifying a Rule

To modify the rule, double-click on the name of the rule in the object window. The Alter Rule window is very similar to the Alter View window.