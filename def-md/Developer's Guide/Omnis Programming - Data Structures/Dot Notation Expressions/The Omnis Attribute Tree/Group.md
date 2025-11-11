q The current mouse cursor icon ($ccursor)

Finally, you can get the width and height of the main Omnis window drawing area.
q The current width of the Omnis drawing area in pixels ($width)
q The current height of the Omnis drawing area in pixels ($height)

Group
The group object type represents the dot notation groups, attributes that contain
lists of objects.  A group is a collection of Omnis objects and has a set of
operations that let you manipulate the individual items in the group.   The group
has no properties of its own, just methods.
q $first and $next return the first and next items in the group.  $findname

returns the first item it finds in the group with a specified name.  $findident
finds the first item in the group with a specified identifier.

q $count returns the number of items in the group
q $add, $addbefore, and $addafter each insert a new item into the group.

$remove removes a specified item from the group.

Group

$add
$addbefore
$addafter
$appendlist
$count
$findident

$findname
$first
$insertlist
$next
$makelist
$remove

q $makelist copies the group items into a list.  $appendlist adds the group items to the end of an already
existing list.  $insertlist inserts the group items into the specified list at the specified line (line 1 if the
line number is less than 0).

