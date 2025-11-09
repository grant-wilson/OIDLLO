# Delete with confirmation

Displays a confirmation dialog before deleting the current record in the main file.

**Platform:** All

**Parameters:** 
- `message` (text) - Optional custom confirmation message

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Delete with confirmation [{message}]
```

This command displays a message asking the user to confirm or cancel the deletion and, if confirmation is granted, deletes the current record in the main file. An error is reported if there is no main file.

If a message is not specified, Omnis uses a default message. The message can contain square-bracket notation which is evaluated when the command is executed.

If the current record is deleted, the flag is set; otherwise it is cleared. If the **Do not wait for semaphores** option is on, the flag is cleared if the record is locked.

## Examples

This example allows selected records in the main file to be deleted:

```omnis
Set main file {f_clients}
Set search name S_no_money
Open window W_show_balance
Find first on SURNAME (Use search)
Repeat
    Redraw windows
    Delete with confirmation {Delete [SURNAME]'s record?}
    Next (Use search)
Until flag false
```