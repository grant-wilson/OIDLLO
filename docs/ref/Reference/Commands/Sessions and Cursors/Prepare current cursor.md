# Prepare current cursor

This command sends the SQL statement for the current cursor to the DA Module (Server) for interpretation and validation. While this step is normally performed implicitly as part of an execute operation, it can be made explicit using this command.

**Platform:** All

**Parameters:** None

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Prepare current cursor
```

## Description

SQL statement execution involves three distinct stages:

1. **Prepare** â€“ Always required. The SQL statement is sent to the database server for parsing and validation.

2. **Execute** â€“ Always required. The prepared statement is executed on the database server.

3. **Describe** â€“ Only required if the statement returns results (e.g., a `SELECT` statement).

An Omnis `Execute SQL script` command performs stages 1 and 2 automatically. The `Prepare current cursor` command performs only stage 1, leaving stage 2 to be performed by a subsequent `Execute` command. Stage 3 is always performed automatically as the first action of a `Fetch` operation.