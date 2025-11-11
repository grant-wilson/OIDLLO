# Using Search Formats in Procedures

To use a search within a procedure, the search must first be made current with the `Set search name` command. In the following example, the `Set search name` command is included in the procedure before printing the report:

```omnis
Set main file {F_COMMAND}
Set report name R_LIST1
Send to screen
Set search name S_LONDONERS
Print report (Use search)
```

> **Note:** Don't forget to click on the **Use search** check box when entering the `Print report` command line. The `Prompt for search format` command can be used to display a dialog box in which the end user can choose from the list of search formats.

In this procedure, the `Find first (Use search)` is used to select the first record for printing. The command `Next (Use search)` locates the next record that meets the search.

```omnis
Set main file {F_COMMAND}
Set report name R_LIST1
Send to screen
Prompt for search format
Find first (Use search)
Prepare for print
Repeat
    Print record
    Next (Use search)
Until flag false
End print
```