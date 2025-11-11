# Report Procedures

## Calling Procedures with Report Totals

When calling between procedures that handle report totals, note the following behavior:

```omnis
; Procedure 1, Calls procedure 2

Calculate TOTAL as 0

Call procedure 2

Ok message {TOTAL is [TOTAL], but #1 is [#1]
```

```omnis
; Procedure 2, Prints report

Print report

Calculate #1 as TOTAL

; TOTAL now contains the totalled value
```

## Selecting the Report Order

As described earlier, the report generator sorts the records using up to nine levels of sort order. The sort fields are set up using the **Sort Fields** item of the **Modify report** menu. However, sorting order can be specified by a procedure using the `Set sort field` command. This enables you to provide the end-user with a choice of sort options when a report is printed, without the need to define several reports that differ only in their sort fields.

The following extract of a procedure allows the user to change the sort order:

```omnis
; ...

; ...

Clear sort fields

Set sort field COUNTRY

Yes/No message {Sort by Town?}

If flag true

Set sort field TOWN (Upper case)

Else

Set sort field NAME (Upper case)

End If

Print report
```

Sort fields set up in this way are cumulative, so each time a new `Set sort field` command is encountered, it is added to the list of sort fields until the limit of nine is reached.

The **Upper case** option for the `Set sort field` command causes Omnis to convert the field to upper case for the purposes of sorting records. This prevents the sort order being scrambled by indiscriminate use of upper and lower cases in names, etc.