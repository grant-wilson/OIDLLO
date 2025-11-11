# Find Table

The Find table is similar in concept to the SQL Select table but has the distinct advantage that you can navigate both backward (Previous) and forward (Next) through the records. 

**Platform:** All

Simple Finds create Find tables which are no more than references to the chosen index and cause no special processing of records. Whenever a `Find` command is used, a Find table is created. Each main file can have its own Find table in memory.

Once a Find table has been created, subsequent `Next` or `Previous` commands will use the table provided the commands have an empty or the same Index, and the same (or empty) search and exact match conditions.

Find tables can be created with a search format by selecting the Use search option. The search is associated with the table when the table is built, and subsequent changes to the search conditions have no effect on the table.

## Current Record Buffer

The current record buffer (or CRB) is stored in RAM and holds the current data. When a main file is selected and a window opened, the current record buffer reserves a space for the current record in the main file and any records in the connected files. The `Find` commands use the data in the current record buffer to build the Find table.