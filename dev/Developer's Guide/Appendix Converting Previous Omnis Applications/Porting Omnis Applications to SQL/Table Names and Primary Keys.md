# Data Access Procedures

Once you move to the SQL environment, all access to the data is through procedures. You must write new procedures for all standard buttons (Next, Previous, and so on). It makes sense to move all your data access procedures to a menu format and to call these procedures from the buttons on windows. You can write some general-purpose data access procedures with the table name and key field names passed as parameters to the procedure. See *Designing a Client/Server Omnis Application* and *Client/Server Programming* for more tips on this.

If your library makes extensive use of standard functions, you can trap calls to these standard functions and call the SQL access procedures through a control procedure.

The Omnis functions for Next and Previous are not natural to implement on a SQL-based server unless you number each record sequentially. SQL databases work more naturally by creating subsets of the rows and then stepping through them (rather than through the whole file as you would with a Next button). Several examples on the SQL release disks have self-contained query windows you can use in your libraries.

## Table Names and Primary Keys

You can call general-purpose procedures from within your windows to access the data on the server. Each routine you call must know the name of the SQL table and the primary key for that table. As you develop windows and procedures for server data access, format variables store the name of the current table and primary key for use in update statements. You can pass these variables to the called procedures as parameters, for example:

```omnis
Format variable F_TABLE (Character)
Format variable F_PKEY (Character)
Calculate F_TABLE as 'ELEMENTS'
Calculate F_PKEY as 'ATNUM'
Call procedure SQL/30 (F_TABLE,F_PKEY) {SQL Delete Proc}
```

Procedure 30 might look like this:

```omnis
Parameter P_TABLE (Character)
Parameter P_KEY (Character)
Perform SQL { DELETE FROM [P_TABLE] WHERE wherenames([P_KEY]) }
If flag false
    Ok message {Error [sys(131)] in DELETE proc}
    Reset session
End If
```

When you convert standard Omnis windows to SQL, you can detect clicks on the pushbuttons Next, Previous, Delete, and so on with a simple window control procedure. You can then use this to call your SQL data access procedures, for example:

```omnis
; Window control procedure
If #NEXT
    Call procedure SQLPROCS/12 {Fetch records}
Else If #FIND
    Call procedure SQLPROCS/13 {Find records}
Else If
    ; etc
End If
```

You enable standard pushbuttons such as Delete and Edit only when there is a valid Omnis record in the CRB, so you have to change the attributes of the pushbuttons using the window editor.

## Child File Considerations

For the child file, a new field has to be created to hold a copy of the foreign key created on the server.