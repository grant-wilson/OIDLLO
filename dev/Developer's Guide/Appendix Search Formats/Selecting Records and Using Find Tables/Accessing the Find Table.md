# Find Table Optimization

For files with more than 5000 records, Omnis avoids physically loading and sorting the records in memory if it can find a suitable index in the correct order.

If the Main file contains less than 5000 records, if the time to sort the record set is not too great, and if there is an index field used in the search that avoids reading and filtering unnecessary records, it is used to read in the subset of records; the records are then physically sorted and stored as a physical table of records in RAM.

If you define more than one sort field, records are read in using an index chosen by analyzing the search for the best index; the records, once read into memory, are then sorted and held in RAM as a physical table of records.

**Note:** Enter the same sort field twice to force Omnis to use the index implied by the `Find` or `Search`.

## Accessing the Find Table

Once a find table is created, the `Next` and `Previous` commands are used to load the records into the current record buffer. These commands should be used without any options if you want to use the existing find table:

```omnis
Find first (Use search)
; first record is in the CRB
Repeat
  Add line to list
  Next
Until flag false
; Flag cleared when no more records
```

The flag will clear after the last record that matches the search has been read. If `Next` is used after the flag false condition, then you'll get the first record in the find table again.

If you use options such as an Indexed field, Search, or Exact match in a `Next` or `Previous` command and these are different from those used in the `Find`, the find table has to be rebuilt when the `Next` command is encountered. As a general rule, use the `Next` and `Previous` commands without any options if you want Omnis to step through the current find table. The command `Clear find table` clears the table.

**Important:** Omnis allows you to build one find table for each main file setting. If you have more than one open data file, each data file has its own current record buffer and find tables.