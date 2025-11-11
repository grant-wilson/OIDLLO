# Testing Reference Values

A reference variable which you have not set is empty. A reference you have not set to a value returns false.

```omnis
Local variable LREF (Reference)

If LREF
   OK message {Reference is true}
Else
   OK message {Reference is empty}
End If

Calculate InvoiceTotal as LREF
; InvoiceTotal is now also empty
```

# Dot Notation Cookbook

This section gives you some examples of using the dot notation, both simple and clever. You should work through all or most of them to get comfortable with the way the dot notation expressions work.

## Lists and Dot Notation Expressions

You can use the notation to deal with lists much more powerfully than with the equivalent commands. See the section above on Lists for details on lists, including special list access features of the dot notation.

### Getting Column Count

This example gets the number of columns in a list:

```omnis
Calculate cols as $fvars.LIST1.$colcount
```

### Setting List Values

This example sets a value in the list (column 3, row 1):

```omnis
Calculate LIST1(3,1) as 'New Value'
```

If the column parameter is a name of a field or variable, Omnis looks for the matching field or variable in the columns of the list (column `FIELD1`, row 1):

```omnis
Calculate LIST1('FIELD1',1) as 'New Value'
```

> **Note:** The `lst()` function can only read from a list, it cannot replace a value in a list. The dot notation is more powerful in this case.

### Adding Columns

In the next example, a new column is added using the `$add()` attribute:

```omnis
Calculate RESULT as LIST1.$cols.$add('NewField')

OK message {Addition of column was [pick(RESULT,'Failure','Successful')]}
```

### Converting Groups to Lists

The `$makelist` group attribute converts a group into an Omnis list. Thus, you can create a list of all the indexes in a file format:

```omnis
Calculate FILE_INDEXES as $files.FILE1.$indexes.$makelist($ref.$fieldname)
```

> **Note:** Notice the use of `$ref` here to refer to the object in the group. This attribute passes the reference to the object into the `makelist` function so that `makelist` can access the group items.