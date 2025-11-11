# Wait for Semaphores

This command causes all commands which set semaphores to wait with a lock cursor until the semaphores for the required records are available.

**Platform:** All

**Parameters:** None

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Wait for semaphores
```

## Description

When a library is first selected, `Wait for semaphores` is automatically enabled to ensure compatibility with existing libraries. It causes all commands which set semaphores to wait with a lock cursor until the semaphore is available, and then return with the flag set. If the user cancels the operation with Ctrl+Break (on Windows) or Cmd+Period (on macOS), the command returns with the flag clear.

### Semaphores

Semaphores are internal flags or indicators set in the data file to show other users that a record has been required elsewhere for editing. Semaphores are only set when running in multi-user mode, that is, when the data file is located on a networked server, a Macintosh volume, or on a DOS machine on which SHARE has been run.

The commands which set semaphores include: `Prepare for edit`, `Prepare for insert`, `Update files`, `Delete`, and (if PFU mode is on) `Single file find`, `Load connected records`, `Next`, `Previous`, and `Set read/write files`. Auto finds on windows always wait for semaphores.

The Edit/Insert commands from the Commands menu always wait for a semaphore, as do automatic find entry fields.

## Examples

```omnis
Wait for semaphores
Prepare for edit  ;  Waits for record if locked by another user
Enter data
Do not wait for semaphores
If flag true
   Update files
   If flag false
      OK message {File was locked, update failed}
   End If
End If
```