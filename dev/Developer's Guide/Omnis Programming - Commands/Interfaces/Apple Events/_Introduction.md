# Publishing Reports

Any report can be printed to an edition file and shared with other libraries. The `Send to publisher` command is part of the **Select destination** group and directs all subsequent reports to the edition file for the library in tab-delimited form.

An edition name is specified, and if this is empty, then the previous report publisher is used (or an edition named `library name-report` is created if no previous publisher exists). The flag is set if a publisher is successfully set up.

Here is some example code:

```omnis
Send to publisher {MyApp-Report}
Set report name RSales
Print report
Send to publisher ; Creates default edition name and cancels MyApp-Report
Print ad hoc report {AHR1}
```

# Apple Events

Apple events are a system of messages defined by Apple to allow applications to send commands and data to each other. For example, your current Omnis library can launch a spreadsheet, open a document, and publish it in an edition. Similarly, a Hypercard stack can send a procedure script to Omnis, execute it and publish the output of a report for use within the stack.