Index

Notation

[$root.$libs.LIBRARYNAME.$files.]FILENAME.$head.
$indexes.INDEXNAME.Attribute

Attribute

an index attribute

You can define as many indexes as you want in each file format. For each indexed field in a data file,
Omnis maintains a table of Record Sequencing Numbers from which it can retrieve the indexed field in
sorted order. This allows for very fast lookups to an Omnis data file. The indexes for a particular file are
stored in the $indexes group. To insert a new index, use $add(fieldname,unique,upper case,indexed length).

Attribute
$name
$desc
$obj
$format
$unique
$simple
$uppercase
$fieldname
$parts

Can assign Description

YES
YES
NO
NO
YES
NO
YES
YES
NO

name of the index
description of the index
object containing the index (may be empty)
format containing the index (may be empty)
true for a unique index
true for a simple index on only one field
true for upper case only entry fields
field name of the object
group of index parts

