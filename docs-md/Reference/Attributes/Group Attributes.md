Group Attributes

Notation

[notation.]GROUP.Attribute

Attribute

a group attribute

A group is a special type of object that groups related items. The string

[notation.]GROUP.Attribute

is valid for any group item. For example,

$root.$winds.$count

will return the number of open windows, whereas

$reports.REPORTNAME.$head.$sorts.$count

returns the number of sort fields for the specified report. The $cando attribute is false for objects other than
group items, although you can use group attributes against other objects without raising an error.

The attributes $add and $remove add and remove items from a group; the result depends on the group itself.
For example, if you add a window to the $winds group, Omnis opens the window.

The expression
[notation.]GROUP.$add.$desc

gives the parameters you must supply to add a new item to the group. For example,

$topwind.$objs.$add.$desc

returns
"$add(type,top,left,height,width,invisible,disabled) or
$add(object) adds a new field or object to the window"

which tells you the parameters you need to add an item to the $objs group for the topmost open window.
The following attributes apply only to groups.

Attribute
$first
$next
$findname
$findident

$add

$addbefore
$addafter
$remove
$makelist

$appendlist
$count

Can assign Description

NO
NO
NO
NO

NO

NO
NO
NO
NO

NO
NO

returns the first item in the group
$next(item) returns the next item in the group
$findname(name) returns a named item from within the group
$findident(ident) returns the item with the specified unique numeric
identifier from within the group
$add(type,top,left,height,width,invisible,disabled) inserts new item into
group
$addbefore(item) inserts a new item into the group just before item1
$addafter(item) inserts a new item into the group just after item1
$remove(item) deletes the item from the item group
$makelist(col1[,col2]...) lists the members of a group, for example,
$constants.$makelist($ref.$name,$ref.$desc) creates a list of constant names
and descriptions
$appendlist(list,col1[,col2]...) appends a group to the specified list
$count() returns the number of items in the group

$insertlist

NO

$insertlist(list,line,col1[,col2]...) inserts a group into the specified list at the
specified line

