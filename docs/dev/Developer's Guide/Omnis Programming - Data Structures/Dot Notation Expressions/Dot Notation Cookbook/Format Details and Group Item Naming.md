# Working with Library Objects

This example adds a new window in the current library:

```omnis
Calculate #1 as $clib.$windows.$add('win1')

If #1 = 1
   OK message {Created a new window}
Else
   OK message {Can't make window 'win1'}
End If
```

`$clib` is the current library and `$windows` is the group of windows. The `$add()` function takes the name of the object to insert into the group.

> **Note:** Changing attributes in any format happens only in memory. If you want the change to be permanent, you need to issue the Save format command.

## Format Details and Group Item Naming

When naming details in formats, you can either use the field number or the field identifier:

```omnis
$reports.MYREPORT.$objs.1001
```

Or, in the case of files, the field name. For a window, you use the name of the field that the procedure editor gives. For example, to change the color of the Next button:

```omnis
Calculate %R as $windows.MYWIND.$objs.Next.$forecolor.assign(3)
Open window MYWIND
```

One of the advantages of using dot notation expressions over Omnis commands for testing aspects of fields is the ability to use the field identifier instead of the field number. The latter changes when you reorder the fields, while the former does not.

For example, the Omnis command:

```omnis
Disable fields 1 to 1
```

disables field 1, while the notation expression in a Calculate command:

```omnis
Calculate $cwind.$objs.1017.$enabled as kFalse
```

does the same thing if field 1017 is the first field on the window. If you later reorder the fields, this field will still be field 1017, but may be the second or third field in the window.

The expression:

```omnis
If $cwind.$objs.1001.$enabled
```

is a more compact test (and not subject to reordering) than the command:

```omnis
Test for field enabled 1
If flag true
```