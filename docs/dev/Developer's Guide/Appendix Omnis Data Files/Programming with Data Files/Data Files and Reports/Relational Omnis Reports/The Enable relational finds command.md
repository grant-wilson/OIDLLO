# Relational Omnis Reports

Omnis supports relational files in three ways:

- Through the Omnis connection (see above)
- Through Auto find fields on reports
- Through the `Enable relational finds` command

## Auto Find Fields on Reports

You can relate files by including indexed fields in each file that hold common values, such as Customer Code in the example below.

When an invoice report is designed, fields in the Subscriber file can be included provided that you place a Calculated, Auto find, `SUB.C_CODE` field in the record section. Its calculated value must be entered as `INV.C_CODE`.

The field's function is to read in the Subscriber file records as each record in the child Invoice File is read in. The Auto find attribute causes a single file find to locate the related subscriber record ready for sorting and printing.

## The Enable Relational Finds Command

The third method uses a fully relational approach: you use indexed key fields to perform relational joins in combination with the `Enable relational finds` command. Using indexed key fields to relate records, as you would in a SQL database, you set up a search to define the join. If the key fields in the two files are called `C_KEY` and `P_KEY`, a typical procedure is:

```omnis
Enable relational finds (Use connections) {FILE_C,FILE_P}
Set sort field C_NAME
Set search as calculation {(C_KEY=P_KEY) & (AccountBal>1000)}
Print report (Use search)
Disable relational joins
```

In practice you should keep the number of relational files down to three, because a large number of records might have to be loaded into memory and it could be slow. The index is chosen by Omnis and a sort field is required to specify the order of the records.

This approach is also useful where you have used connections to relate a child-parent-grandparent relationship. As an alternative to using the `Load connected records` command (discussed later), the following procedure makes the report relatively simple to print:

```omnis
Enable relational finds (Use connections) {FILE_C,FILE_P,FILE_GP}
Set sort fields C_NAME
Set search as calculation {AccountBal>1000}
Print report (Use search)
Disable relational joins
```

There is often a choice of ways to print a report and the third option should be reserved for cases where the total number of records in the files is strictly limited by a search. Without a search, the number of records