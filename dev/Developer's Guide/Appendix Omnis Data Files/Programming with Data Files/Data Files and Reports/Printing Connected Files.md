# Printing Connected Files

When records are printed from the parent and child files, the child file is made the main file and Omnis takes care of the rest. The connected parent records are read in automatically and you can sort on any combination of fields.

The absolute upper limit on the number of joined files is 10. Note that when files are joined, the number of records read into memory is the product of the number in each of the joined files (R1*R2*R3).

## Multi-Level Hierarchies

There are many situations where reports need to be produced using records from the child, parent, grandparent and even great grandparent files. This requires either some careful procedure design or the use of common unique key fields to create relational joins.

Consider a hierarchy of connected file formats where for each grandparent record (one per contract), all the related invoices together with related invoice items need to be printed. Three procedures are designed, one for each of the `FJOBS`, `FINV` and `FITEMS` files. Each procedure calls the one below in the hierarchy.

### Nested Procedure Approach

As each procedure calls the lower one, it leaves a parent record in the buffer, so that when the lowest procedure prints the items, the parent, grandparent and great grandparent records are available in the buffer for printing.

The general procedure can be nested to any number of levels. Each procedure is made reversible so that when a lower one terminates, returning to the previous level, the contents of the hash variables and main file setting are recovered, and the procedure continues as if the call had not been made.

When all the grandparent records have been located, the procedure terminates.

#### Example: Three-Level Hierarchy

Here are the three procedures:

**1. Invoice reports**

```omnis
Set report name RINVREPORT
Prepare for print
Begin reversible block
Set main file {FJOBS}
; to grandparent, grand parents are connected
While flag true
   Calculate #S1 as GPCode
   Call procedure MINV/9 {Get parents}
   Single file find on GPCode (Exact match){#S1}
   Next
End While
End reversible block
End print
```

**9. Get parents**

```omnis
Begin reversible block
Set main file {FINV}
; to parent
Find on J_NUMBER (Exact match)
While flag true
   Calculate #S1 as PACode
   Call procedure MINV/10 {Get children}
   Single file find on PACode (Exact match){#S1}
   Next (Exact match)
End While
End reversible block
```

**10. Get children**

```omnis
Begin reversible block
Set main file {FITEMS}
; to child
Find on I_INVNUMBER (Exact match)
While flag true
   Print record
   Next (Exact match)
End While
End reversible block
```

If the first `Find` in procedures 9 and 10 fail, the records for that grandparent are not printed, because there is no continuous link from top to bottom.

## Alternative Methods

### Bottom-Up Approach with Load Connected Records

An alternative method for locating records in the hierarchy is either using the `Enable relational finds` command, or defining a procedure that reads through the child records (start at the bottom) and uses the `Load connected records` command to load the grandparent record for each child file record:

```omnis
Set main file {FChild}
Find first (Use search)
Repeat
   Load connected records {FPARENT}
   Print record
   Next (Use search)
Until flag false
End print
```

This procedure may, at first glance, seem like an improvement on the three earlier ones, but note that the records are ordered according to a child record index. There is no way of analyzing the data in grandparent or parent order because of the bottom-up view of the data. You can also combine this method with a list so that the records can be sorted.

### Duplicate Key Field Approach

If you want to make life really easy, simply store a duplicate of a uniquely indexed parent field in each child file (a parent being the child of the grandparent). This common field can then be used as a key to locate records in the file above and also as an index on which to sort the child records. 

This is the method adopted by many commercial databases that lack the power of built-in file connections. It does, of course, waste storage space.