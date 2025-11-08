Find last

Platform:
Parameters:

All

Reversible:

YES

Flag affected:

YES

Field name (must be indexed)
¤ Use search
¤ Use sort

Syntax:

Find last on field-name [([Use search][,Use sort])]

This command automatically locates and displays the last record in a file using a specified indexed field.
The Find last command can be used to locate the last record added to a file by using the record sequencing
number as the index. The flag is set false if no record can be found.

The Use search option is used in conjunction with the specified indexed field to select the last record which
fulfills the search specification. If the search is a calculation, the optimizer will choose the best index if the
index field is left blank.

Whenever a Find command is used, a Find table is created which determines the order in which records are
displayed using subsequent Next and Previous commands. Once a Find table has been created, subsequent
Next or Previous commands will use the table provided the commands have an empty or the same Index,
and the same (or empty) Search and Exact match conditions. A Clear Find table, a new Find on the same
file or Next/Previous commands with a new (non-blank) index or a Search or Exact match where the
original Find had none, will clear the Find table.

The Use Sort option works in conjunction with the current sort fields (see Set sort field) to create a table of
entries from the data file which are sorted into an order set by up to 9 sort fields. Refer to the Find
command for details of the Find table and its use.
Begin reversible block

Set main file {FINVOICES}
Find last on INV_NUMBER

End reversible block
OK message {Last invoice record inserted was RSN [I_SEQ]}

