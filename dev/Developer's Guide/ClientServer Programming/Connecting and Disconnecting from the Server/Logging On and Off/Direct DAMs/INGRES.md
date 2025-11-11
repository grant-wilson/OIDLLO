# Direct DAMs

## INFORMIX

The `Set hostname` command takes the INFORMIX database name as its argument. `Set username` does nothing. `Set password` is optional, but you can use the term `EXCLUSIVE` if you want exclusive access to the database or `SHARED` (the default) if you want shared access.

> **Note:** You should turn off Unique Fieldnames, turn on Mixed Case Fieldnames and turn off Case Sensitive Fieldnames via the **File >> Omnis Preferences >> Options** menu. This combination works best with INFORMIX. INFORMIX converts all table and column names to lower case and is case insensitive.

## INGRES

The `Set username` and `Set password` commands are optional. If you use the `Set username` command, user name is the INGRES user name. You can use the `Set password` command to specify up to twelve space-separated INGRES flags. The flags are the same as those the INGRES sql command uses.

> **Tip:** The INGRES DAM supports the `Set batch size` command; suggested values are in the range 0 to 40. A batch size of 0 restores the INGRES automatic default. For optimum retrieval speed, try a combination of:
> 
> ```omnis
> SET LOCKMODE SESSION WHERE READLOCK=NOLOCK
> ```