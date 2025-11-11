# The Report Record Buffer

The `Print report` command, as well as any report printed using the built-in report generator, sets up its own record buffer before reading in records for printing. This means that you can print a report without worrying about restoring the current record afterwards. You can even print a report while in `Prepare for` mode without causing any errors when the `Update` command is reached. After the report is printed, the totaled values are transferred to the CRB but when the procedure containing the `Print report` command terminates, the fields are restored to the pre-report values.

The `Print record` command, in contrast to the `Print report` command, prints reports on a record-by-record basis. In this case, the report buffer is not used; data is taken from the current record buffer.

The following example illustrates how the totals calculated in the report can be saved: