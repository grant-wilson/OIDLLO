# Multiple Sessions: the Server Melting Pot

It used to be that in large shops you would have a single mainframe database and every application would access it. With the arrival of client/server computing, it became possible to access multiple servers. As time went on, those servers often ran different database software, making it difficult to write application clients. Omnis not only makes it possible to connect to multiple servers but to multiple servers running different database managers by using the Omnis session.

## Understanding Sessions

A session is a named connection between Omnis and a database server. You use the `Set session` command to set up a session and to switch between sessions:

```omnis
Set session { session_name }
```

The session name can have up to fifteen characters and is case insensitive. Setting a session makes that session the current session. If you use a session name already set, the named session becomes the current session.

> **⚠️ INFORMIX does not support multiple sessions.** You must logoff and logon to another database, and you can't access two at once.

All the session commands (`Open cursor`, `Prepare current cursor`, `Commit session`, and so on) apply to the current session. Each session has a set of objects (select tables, import file, error status, and so on) that let it manage the individual server connection. You can have any number of sessions going on at once, subject to memory limits, so you can connect to many different types of server at the same time.

> **💡 Note:** If you issue a SQL command and you haven't set a session up, Omnis creates a default session called `CHANNEL_1` as the current session. This means that if you don't need multiple sessions, you need never use the `Set session` command.

## Transaction Management Across Multiple Sessions

It is important to understand how your servers process transactions and that you must coordinate all transactions among multiple servers, since the individual database managers on the servers don't communicate with one another. See the overview above for an introduction to the concept of transaction management and the section below on transactions for a description of the Omnis commands relating to transactions. These sections tell you how to manage a transaction in a single session, but not in multiple sessions.

Unlike a single database server session, a multiple-session client application has multiple server transactions progressing in parallel. At any given moment in time, each session has a single transaction going. The diagram shows how transactions can interact: you can select data from one server and update another server while a third server waits for an insert done after successful completion of the update. In this case, you can consider all three sessions part of a single, large transaction. All the transactions start at the same point and commit or roll back at the same point. The only trick here in Omnis is that you must commit or roll back the individual sessions with three separate `Commit session` commands.

### Example: Multiple Session Update

For example, here is a procedure that updates a row in a lookup table in an ORACLE database based on a value retrieved from an Rdb database:

```omnis
Format variable CHAR255 (Character 255)

; The following procedures create a session and
; logon to the database servers, setting the
; individual session names.

Call procedure M_DB/10 ( 'Session1' ) ;; Logon to Rdb
Call procedure M_DB/23 ( 'Session2' ) ;; Logon to ORACLE 7

; Read the rows from the Rdb server
Perform SQL { set connect default }

If #F=0&sys(131)<>-1015
  OK message { [sys(131)]//[sys(132)] }
End If

Perform SQL { select char255 from testtypes }

If flag false
  OK message { [sys(131)]//[sys(132)] }
End If

; Fetch the row.
Map fields to host { CHAR255 }
Fetch next row

If flag false
  OK message { [sys(131)]//[sys(132)] }
End If

; Change to the other session before executing
; the SET CONNECT statement. This preserves the
; cursor and select table in the first session.
Set current session { Session2 }

; Update the ORACLE row.
Perform SQL { update testtypes set char255 = "X" where char255 = @@[CHAR255] }

If flag false
  OK message { [sys(131)]//[sys(132)] }
End If

; Commit both sessions.
Commit current session

If flag false
  OK message {[sys(131)]//[sys(132)]}
End If

Set current session { Session1 }
Commit current session

If flag false
  OK message {[sys(131)]//[sys(132)]}
End If
```

**Session Flow Diagram:**
```
Session1 (Rdb) → Rdb Database → CHAR255
                                    ↓
Session2 (ORACLE) → ORACLE Database
```

After looking over this example, you may be less inclined to try this kind of thing. However, you can make your code a lot cleaner by encapsulating many of the common elements into separate procedures, then calling the procedures to execute the separate, individual transactions, testing for results in the main transaction procedure. You can also use error handlers to simplify error checking as well.

## Risks and Considerations

You do have a slight exposure to trouble doing this kind of transaction. If a server that has not yet committed crashes after you have committed a part of the multiple transaction, you can be in a state of having committed part of the transaction with no ability to commit the rest of it.

In this instance, you will either have to have code to back out the transaction using SQL statements (and the accompanying Omnis variables tracking the changes for this manual undo) or you will have to clean up the transaction using database maintenance utilities. You should carefully evaluate the risks in doing this kind of multiple-session transaction. Don't do it in a highly valuable, online transaction processing application.

The standard approach to handling this kind of problem is distributed database management, which makes available a two-phase commit protocol. This kind of transaction management coordinates multiple, distributed transactions, asking all participants if they are ready to commit (phase 1), then committing (phase 2). Unfortunately, though individual DBMSs have distributed capabilities, there is still no vendor that supplies software to manage transactions across multiple managers. You're on your own.

## Simpler Multiple-Session Use Cases

You can do simpler multiple-session programming that doesn't involve treating the whole set of sessions as a single transaction. This can still be quite useful. For example, you can submit two queries against two separate servers. You can thus display data from two sources with no transaction management consequences since you are not changing the data.