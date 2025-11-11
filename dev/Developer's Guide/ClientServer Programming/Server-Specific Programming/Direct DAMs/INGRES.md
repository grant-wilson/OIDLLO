# Direct DAMs

## INFORMIX

The INFORMIX DAM does not support multiple sessions. You must logoff and logon again to access another database.

You can run stored procedures in INFORMIX with the `EXECUTE PROCEDURE` statement.

## INGRES

The INGRES DAM supports multiple sessions and cursors. Each session or cursor corresponds to an INGRES cursor that has the same name as the Omnis session or cursor.

> **Note:** Omnis forces all session names to upper case but is case-insensitive when looking up names. INGRES requires lower-case cursor names for cursor updates and deletes to work, and therefore the DAM forces all cursor names to lower case. INGRES is case-insensitive for the actual SQL for cursor deletes and updates.

For a cursor update to succeed, you must issue the select with a `FOR UPDATE` clause.

```omnis
Declare cursor { Fetch_Chan }

Perform SQL { select * from x for update of selectnames(x) }

Fetch next row

Declare cursor { Update_Chan }

Perform SQL { update x updatenames(x) where current of Fetch_Chan }

Set current cursor { Fetch_Chan }

Fetch next row

Set current cursor { Update_Chan }

Perform SQL { delete from x where current of Fetch_Chan }
```

### Stored Procedures

The INGRES DAM supports the following statements to handle stored procedures:

- `CREATE PROCEDURE`
- `DROP PROCEDURE`
- `EXECUTE PROCEDURE`

For `EXECUTE PROCEDURE`, Omnis does some local syntax checking and returns -9999 through `sys(131)` if there is an error. The DAM provides a way to return values to Omnis from the procedure. To return an integer value to Omnis,