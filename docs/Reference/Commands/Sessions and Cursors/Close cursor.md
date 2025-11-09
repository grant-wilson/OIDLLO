# Close cursor

Closes a named cursor or the current cursor in an SQL session.

**Platform:** All

**Parameters:** Cursor name (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Close cursor [{cursor-name}]
```

This command closes the named cursor. If `cursor-name` is not provided, the current cursor is closed. 

If there is only one remaining cursor in the session, this command quits the session. It is equivalent to:

```omnis
Set current cursor {SQL_1}
Quit cursor(s) (Current)
```