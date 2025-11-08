Enable relational finds

Platform:
Parameters:

All

YES

Reversible:
¤ Use connections
List of files

Flag affected:

NO

Syntax:

Enable relational finds [(Use connections)] {file1,file2[,file3]...}

This command causes all Find tables to be built relationally, ignoring the main file. The file list is a list of
files to be joined and, if Use connections is checked, all connections between the joined files are made when
building the table. In effect, the connections provide the relational joins, that is, "sequence number =
sequence number". So if there are three files: F1, F2 and F3, with F1 (child file) connected to F2 (parent
file) and F2 connected to F3:
Enable relational finds (Use connections) {F1,F2,F3}
Print report

will result in a child/parent/grandparent report. If no other search conditions were provided, the SQL where
clause for this report would be generated from the internal Omnis connections and would look like this:
"...where F1.connection_number = F2.sequence_number and F2.connection_number = F3.sequence_
number". When key fields are used to join records, a search is used to set up the "Where" condition, for
example:
Set search as calculation {(F1.city=F2.city) & (F1.date>=#D)}
Enable relational finds {F1,F2}
Build list from file (Use search)

This will generate a list containing fields from records from F1 and F2 which have the same values in the
"city" fields and with F1.date greater than today's date (and ignoring the connection between F1 and F2 as
well as the main file).

When relational finds are enabled, the index field specified for find and build list commands is ignored. It is
necessary to use a sort to determine the order of the table.

The Disable relational finds command causes a reversion to the default situation where the main file and its
connected parent files are joined using the connections. The Enable relational finds and Disable relational
finds commands are both reversible and do not affect the flag.

