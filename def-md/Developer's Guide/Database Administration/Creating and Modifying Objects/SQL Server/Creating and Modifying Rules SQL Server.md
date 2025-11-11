Creating and Modifying Rules SQL Server
A SQL Server rule is a special object stored on the server that you can bind to one or more columns using
the Alter Table window.  The rule enforces integrity constraints on the column values.  See the SQL Server
documentation for more information on rules.

To create a rule, select the Rules line in the object window and click on the Create Object pushbutton.
This displays the Create Rule window.

•  Enter the rule name in the Rule Name field and the parameter name in the Parameter field

(cid:73)(cid:32) The parameter is the symbolic name for the column.  Since you can associate a rule with
more than one column, you can name the parameter anything.  When you bind the rule to
the column, the column name takes the place of the parameter.

When you have defined your rule,
•  Click on the Create pushbutton to create your rule and close the window or click on Cancel to close

the window without creating the rule

To modify the rule, double-click on the name of the rule in the object window.  The Alter Rule window is
very similar to the Alter View window above.

