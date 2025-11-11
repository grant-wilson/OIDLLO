(cid:112)(cid:32) You can get all this information for any list using a dot notation expression (see the

section on Dot Notation Expressions below).  The hash variables below (with dot notation
attribute alternatives) only let you access the current list.

q #L or $line

indicates the currently selected line in the current list; you can assign it a value with the Calculate
command, the Search list command, or by user input when he or she clicks on a line in the associated
list field

q #LM or $linemax

holds the maximum number of lines allowed in the list; it is set to an arbitrary large number by default,
but you can set it to a new number to restrict the line count for that list (see above example)

q #LN or $linecount

holds the number for the last line in the list; you can change this with Set final line number

q #CLIST

the current list name; set by Omnis; read only

q #LSEL

indicates whether a line in the list is selected; you can select a line interactively through a field or by
one of the Select list lines commands in a procedure

List Commands and Functions
See the Omnis Reference manual for a complete reference to the commands that apply to lists.

Three useful list functions are lst(), tot(), and totc().

