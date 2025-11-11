# Prepare for edit

This command prepares Omnis for editing data. It brings records into memory ready for updating and rereads the current records when in multi-user mode if another user has made a change to a record since it was read in. Your procedure can then alter the values of the records. The contents of the current record buffer are not written back to disk until the `Update files` command is encountered.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Prepare for edit
```

## Detailed Description

If there is a window open and you require data to be entered via that window, the `Enter data` command is required after the `Prepare for edit`.

The Edit option on the Commands menu is, in fact, equivalent to the commands:

```omnis
Prepare for edit
Enter data
If flag true
    Update files
Else
    Clear main & connected
    Redraw windows
End If
```

Prepare for edit/insert mode is cleared only by a `Cancel prepare for update`, `Update files`, or `Quit all procedures` command. You can build lists, print reports, and change the main file in the middle of an update without canceling the Prepare for... mode.

## Multi-user Considerations

Records in the current record buffer from Read/write files will be locked when the `Prepare for edit` command is executed. This prevents simultaneous editing of a record. The lock is removed by the `Update files` command or any command which cancels the Prepare for mode.

If the `Wait for semaphores` command is active, a `Prepare for edit` command will wait for a record to become available if another workstation has locked it. If the user presses Ctrl-Break (or Cmd-period on the Macintosh) while waiting for access, the command fails and the flag is cleared. With `Do not wait for semaphores` active, a record lock returns control to the procedure with the flag false.

## Examples

In the following procedure, the Edit mode is used to process the whole of a file. The `Enter data` command is not used as no user intervention is required. The `Update files` command writes data to the disk and clears the Prepare for mode and record locks.

```omnis
Repeat
    Prepare for edit
    If flag false
        Calculate CLBALN as CLBALN-TCCOST
        Update files
    End If
    Next
Until flag false
```

In the next Edit example, the `Enter data` command is included in the procedure so that the end-user can edit the record from the keyboard. Again, the `Update files` command cancels the Prepare for update mode and writes data to the disk.

```omnis
Prepare for edit
Enter data
Update files if flag set
```

The next example has been written to control record locking by preventing Omnis from waiting for a record lock. It takes the form of a general purpose 'prepare for edit' which you can call with a number which tells it how many times to try for a lock if the record is locked by another user:

```omnis
99. GP Prepare for edit
-----------------------
Parameter TRIES (Number 0 dp)
Do not wait for semaphores
Calculate %COUNT as 1
Repeat
    Prepare for edit
    Calculate %COUNT as %COUNT+1
Until #F|(%COUNT>TRIES)
; Keeps trying until flag true OR counter>TRIES
Wait for semaphores
```

## See also

`Prepare for insert with current values`, `Prepare for insert`, `Do not wait for semaphores`, `Cancel prepare for update`