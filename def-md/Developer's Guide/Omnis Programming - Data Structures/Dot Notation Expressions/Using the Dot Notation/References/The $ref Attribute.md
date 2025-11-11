If #OK

If FINV.TOTAL>0

Calculate InvoiceTotal.$forecolor as 3

End If

End If

The following example shows how you can use a reference in a loop to simplify the programming for a
seemingly complex problem:  how to display the names of all the open libraries.

Format variable REF1 (Item reference)

Set reference REF1 to $libs.$first

While REF1

OK message {[REF1.$name] [REF1.$pathname]}

Set reference REF1 to $libs.$next(REF1)

End While

The $ref Attribute

The $ref attribute returns the reference to the object.  For example,

If Object1.$ref=Object2.$ref

the items both refer to the same item, even if the notation expressions that yield them are different.

When used in a parameter list for an attribute, e.g. $group.$makelist($ref.Parameter1...), $ref becomes a
reference to the item which is the subject of the function.  So for a $makelist() which is building a list of
items in a group, $ref is set to each item in the group as the list is built.

When you need to pass an object to a method, you use $ref to refer to the object that is the subject of the
function.  For example, if you want to build a list of items in a group, you can use the expression
$group.$makelist($ref.Parameter1...) to pass in the current item in the group.

Another example:

Calculate %R as Item1.$name.$assign(con($ref.$name,'A'))

; concatenates an 'A' to the name of the item.

; Item1.$name is the subject of the function.

If you want to set a reference to a dot notation expression, you need to be careful about what object you’re
referring to with the reference.  Use the $ref attribute to get the attributes of the last attribute:

Set reference REF1 to $clib().$menus.$first

OK message {[REF1.$desc]}

Set reference REF1 to $clib().$menus.$first.$ref

OK message {[REF1.$desc]}

The first reference shows the description for the first menu format in the current library; the second shows
the text "Returns the first item in the group", which is the $desc attribute of $menus.$first.

