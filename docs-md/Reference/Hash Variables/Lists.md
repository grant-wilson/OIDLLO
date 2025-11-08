Lists

#CLIST
#LM
#L
#LN
#L1,..,#L8
#LSEL
Information such as the name of the current list, the line number of the current line in the current list, the
maximum number of lines in a list, and so on, can be obtained from these variables. All types of list
including local, format and library list variables, as well as list fields defined as part of a file format, affect
these hash variables. #L1 to #L8 are "ready-made" built-in lists.

#CLIST

#L

Read-only string variable which stores the name of the current list. The eight built-in
lists are held as "#L1" to "#L8" (as strings).

Numeric variable which stores the line number of the current line in the current list.
#L=0 if there is no current line or the current list is empty. The value of #L is updated
when a different line in the list is made current. #L is unchanged by list commands
such as Merge lists, Sort lists and Add line to list. A Calculate #L as... command is the
normal way to change #L within a procedure. In addition, Search list searches the list
and sets #L to the first line number which matches the search condition and loads the
values from the selected line into the CRB. If you wish, you can set #L to greater than
#LN or less than 0.

#L1,..,#L8

#LM

#LN

#LSEL

List variables #L1 to #L8 which allow you to create list structures in memory without
the need to declare variables or create file format fields. Initialized to empty, their
values are retained between libraries and are global. Each list must be made current
using the command Set current list before defining the fields for the columns using
Define list.

Numeric variable which stores the maximum number of lines to be stored in a list.
Each list stores its own #LM value which defaults to 100,000,000. By changing the
value of #LM, you can limit the number of lines held in a list. The number of lines you
can store is also limited by the available memory. When lines are added to a list the
flag can be tested and a flag false indicates that either the #LM or memory limits have
been exceeded.

Read-only numeric variable which stores the current number of lines in the current list.
Each list stores its own value of #LN. Its value is changed as lines are added to or
deleted from the list. You can specify its value with the command Set final line number
—this can be used to truncate the list or add blank lines to the end. #LN cannot be
given a negative value or be set greater than #LM.

Read/write boolean variable which stores the selection status of current line in the
current list. #LSEL=1 if the current line () of the current list (#CLIST) is selected. Its
value is changed by the Select list line(s), Deselect list line(s) commands and by the
user clicking on the list field.

