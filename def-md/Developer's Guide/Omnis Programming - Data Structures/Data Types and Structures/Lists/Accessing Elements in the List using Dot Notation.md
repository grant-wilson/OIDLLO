q lst(s1,n2,f1)

returns the value of field f1 from line n2 of list s1; with no list or line parameters, the function uses the
current list and the current line; two variations of the function are: lst(n2,f1) and lst(f1)

q tot(s1,f1)

returns the total of the stored values of field f1 in list s1

q totc(s1,e1)

returns the total of the expression e1 evaluated for each line in list s1

Lists and Fields
There is no automatic link between the selected line in a list and the field values in the CRB.  They are held
separately in memory.  The combo box is the only exception to this rule; in this case, Omnis automatically
copies the list data into the combo box field.

When a user clicks on a line in a standard list, all that happens is that Omnis sets the #L variable and
highlights the line on the field.  You must put code into the field procedure to transfer the values from the
list into the CRB in order to do anything with them.

Load from list transfers the fields in the selected line of the list to the corresponding fields in the CRB.

Accessing Elements in the List using Dot Notation
You can read or update a data element in the list using a dot notation expression of the form "LIST(Col,
Row)", where LIST is the dot notation that resolves to the list object.  Col can be either the name of the field
that defines the column or the number of the column, and Row is the row number.  The column number
starts with number 1 for the left-hand-most column.

Calculate MYLIST(‘FIELD1',1) as 5

replaces the value in the column named 'FIELD1' of row 1 with the value 5.

Calculate LV_CurrentRow as 44

Calculate MYLIST(LV_CurrentField,LV_CurrentRow) as 5

replaces the value in the 44th row (value of the variable LV_CurrentField with the value 5, and is the same
as:

Calculate MYLIST(1, 44) as 5

This example procedure compares two lists with the same number of columns and reports on any
differences between them:

