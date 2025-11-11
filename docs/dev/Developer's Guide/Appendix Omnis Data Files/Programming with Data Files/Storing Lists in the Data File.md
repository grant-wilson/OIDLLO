# Enable Relational Finds

Without the `Enable relational finds` command, Omnis selects records for the main file and its connected parents but not any records related to the connected parents.

Please refer to the Omnis Reference manual for a more detailed description of this command.

## Storing Lists in the Data File

Omnis lets you define list fields in the file format. Omnis stores the content of the list in the data file complete with its column headings, `#LN`, and `#LM`. Once you have created a list field in a file format, you have to define it using a procedure.

Each record in the file can store versions of the list with a different definition. Clearing the file clears the list definition; you must be careful in choosing which version/record you want to work with.

### Example: Storing a Supplier List

This example assumes that the file format `FCONSTANTS` contains a list field, `CO_SUPLIST`, and uses it to store a list of all the suppliers stored in the file `FSUPPLIERS`.

```omnis
Set main file {FCONSTANTS}
Prepare for insert
Set main file {FSUPPLIERS}
; This main file is for list-build
; only - no effect on Prepare for!
Set current list CO_SUPLIST
Define list {FSUPPLIERS}
; This defines the list; the list contains
; all the fields in the file format
Build list from file on SU_NAME
; This does not cancel Prepare for in Omnis
Update files
; This example effectively duplicates
; data on your disk as a list
```

> **Important:** For lists stored in the data file, the `Define list` must come after the `Prepare for` command if you want to store a list successfully.

### Performance Considerations

When a single user is working with an unfragmented data file, the loading time for a stored list and the time to build the list from the file are not that different. For a list that remains fairly static, it makes sense to store it. For small lists (say up to 100 lines) that are continually changing, there is little advantage in saving them to the file.

For choice lists such as Mr, Mrs, Miss, or Dr, and standard options such as stock item colors and sizes, a stored list held in a single record provides an excellent solution. It saves writing the code to build up the list each time the library is launched.

For larger lists that change as each record is altered, you may be tempted to create a file format with which to store the list. The library does not have to build the list as it launches, but your library must waste valuable time updating the stored list each time the data is changed. If several users are accessing the data file, each workstation is held up waiting for the semaphore for the list record when any change is made to the data. There is no advantage here.

### Example: Invoice Items in a Stored List

For example, when you create invoices and purchase orders, it is tempting to store each invoice item in a stored list field as part of the invoice record. This makes programming the window simpler, but creates no end of problems when you want a report. Suppose the file for the invoice contains the following fields:

- `IN_DATE` - Date field
- `IN_AMOUNT` - Numeric field 2 d.p.
- `IN_NUMBER` - Integer invoice number
- `IN_ITEMLIST` - List of items

#### Inserting a New Invoice Record

To insert a new invoice record: issue a `Prepare for insert`, then add the lines to the list and `Update` the file to save the invoice complete with items.

```omnis
Set main file {FINVOICES}
Prepare for insert
Enter data
; Lines are added to the list in enter data mode
Update files if flag set
```

#### Printing an Invoice

To print out the invoice: since you cannot have a list field as part of a report format, you must create a procedure to extract each line from the list, load the fields into the CRB, and use the `Print record` command to send each line to the printer. In this code sample, the report places the invoice number, amount, and date in the subtotal heading section. The record section contains three memory-only fields `ITEM`, `ITEM_PRICE`, and `ITEM_NUMBER`.

```omnis
Set report name RINVOICE
Calculate #L as 0
Prepare for print
Repeat
    Calculate #L as #L+1
    Load from list
    Print record
Until #L=#LN
End print
```

#### Searching for Items Across Invoices

Now comes the difficult part. How can you print a report listing all the invoices containing a particular item? The only way is to load each and every invoice record and, for each one, set up a search and then search the list:

```omnis
Find first
Set search as calculation {ITEM='Socks'}
Repeat
    Search list (From start)
    While flag true
        Call procedure REPORTS/25 {Print Line}
        Search list
    End While
    Next
Until flag false
```

Clearly for anything but a 50K data file, this would take too long, and storing the list in the invoice record would not be recommended.

> **Best Practice:** The advice to anyone planning a library that uses lists is to think carefully before creating stored lists and remember that lines in the list are not the same as a "real" indexed child file.