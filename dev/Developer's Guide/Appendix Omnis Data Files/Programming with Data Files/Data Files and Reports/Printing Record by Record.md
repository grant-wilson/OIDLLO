# Printing Record by Record

The report generator steps through the records printing each record section completely automatically. However, there are situations where you need to examine, modify, and use each record as it is read in. Omnis provides commands to control the printing of each record section record by record.

## Basic Record-by-Record Printing

Using these commands, the equivalent to the `Print report` command is:

```omnis
Set main file {F_CLIENTS}

Prepare for print

Find first on CL_CODE

Repeat

Print record

Next

Until flag false

End print
```

## Manipulating Data During Printing

The `Next` command reads in the next record so that you can place commands in the loop that manipulate the data. For example, you may want the user to verify that a particular record should be printed:

```omnis
Prepare for print

Find first on CL_CODE

Repeat

Yes/No message {Do you want a print out for [AREA_CODE]}

If flag true

Print record

End If

Next

Until flag false

End print
```