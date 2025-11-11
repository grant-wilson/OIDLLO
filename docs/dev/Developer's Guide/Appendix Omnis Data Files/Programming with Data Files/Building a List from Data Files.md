# Building a List from Data Files

You can build a list from fields in the main and connected files by using the `Build list from file` command. It is common to build the list as the associated window is opened by placing the procedure in the initialization procedure for the window. Since Omnis draws the window before the initialization procedure runs, this technique does cause the list to flash the old contents before the second redraw occurs. You can avoid this by building the list before opening the window or by making the list invisible until the contents are ready.

Read the records into memory using a special buffer so as not to disturb the CRB. This procedure builds a list of names and telephone numbers:

```omnis
Format variable FV_ContactsList (List)

Set main file {F_CONTACTS}

Set current list #L1

Define list {C_NUMBER,C_NAME}

Build list from file on C_NUMBER

Redraw Lists
```

The `Build list` command steps through the main file records, adding the values stored in `C_NAME` and `C_NUMBER` to the list held in memory. This continues until reaching the end of the file. You can add a search to filter the records added to the list. If you leave the index field in the `Build list` command blank, the Omnis index optimization routine picks an efficient index for you.