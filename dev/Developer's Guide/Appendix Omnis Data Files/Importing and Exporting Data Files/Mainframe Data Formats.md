# Data Import and Parent-Child Relationships

Before rebuilding the file, create a new numeric field in the parent. Now when the files are imported for the parent, the `PSEQ` data is read into the `PCODE` field.

After the parent file is imported, the `PCODE` field contains a set of unique references that reflect the RSNs of the old data file. They are different from the values in the `PSEQ` field because some records in the original file might have been deleted. When the child file is imported, the import list contains the `PCODE` field, and the `PSEQ` number from the export file is read into it. An exact match find is carried out on the parent file for each imported child record. The connection is established by storing the new RSN of the parent record in the child record; `PCODE` is no longer needed after the child file is imported.

# Mainframe Data Formats

Some mainframe database systems use an import/export format in which the data is placed into fields of fixed length. Most will, however, support a more standard delimited format if pushed. The fixed field length format can be imported and exported using Omnis procedures; here is one possible solution (not tested on a real mainframe!):

## Procedure 1 - Fix Len Out

```omnis
Set main file {FSUPPLIERS}
Send to file
Set print file name {OUTFILE}
Find first
Repeat
    Calculate #S1 as jst(SU_CODE,'4X',SU_NAME,'8X',SU_TOWN,'12X')
    Transmit text to file (add new line){[#S1]}
    Next
Until flag false
Close print file
```

The `jst()` function is the best way of padding the text to a constant width. In this case, spaces are added to the right-hand end of the strings, and the `X` parameter chops off any characters that exceed the length specified.

## Procedure 2 - Fix Len In

To import the same format, you could try:

```omnis
Set main file {FSUPPLIERS}
Prompt for import file
Import field from file into #S1
Repeat
    Prepare for insert
    Calculate SU_CODE as mid(#S1,1,4)
    Calculate SU_NAME as mid(#S1,5,8)
    Calculate SU_TOWN as mid(#S1,13,12)
    Update files
    Import field from file into #S1
Until flag false
```

These two procedures do tend to assume that the total record is made up of relatively short fields; this tends to be the case in typical systems. The procedures can be written in a completely general format, so that the user can choose the fields and specify the field lengths; some useful hints are included in the following section.