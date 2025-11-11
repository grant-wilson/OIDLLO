Defining lists
To create and build lists,
•  Declare a field or variable with the list data type
•  Make this field or variable the current list with the Set current list command
•  Define the field names or variables to use as the columns in the list with the Define list command
•  Build the list
(cid:73)(cid:32) There are eight built-in list hash variables, #L1...#L8.  You need not declare these

variables before you use them.  See the Omnis Reference manual.

Because lists are complex data structures requiring building, and hence programming, you need to ask some
questions before using lists in your programs:
q How long will it take to build the list with live data?
q In a multiuser system, how often should the library rebuild the list to reflect changes made by other

users?

q How much memory is available to build the lists?  As the amount of data grows, will the list continue to

fit into memory and will the list-building time be acceptable?

