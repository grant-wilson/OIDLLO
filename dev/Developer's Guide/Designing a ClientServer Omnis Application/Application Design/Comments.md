# Client/Server Design

See Client/Server Programming and the Designing the Server Database for guidelines specific to client/server systems.

## Comments

Every developer must consider the people who will maintain, fix, modify, or upgrade their code. Even a developer supporting his or her own libraries from more than six months before will have trouble deciphering procedural code, even the intuitive, English-like Omnis code. That is, unless you comment the code.

Omnis gives you two ways to add comments to your libraries:

- Procedure comments
- Object descriptions

### Procedure Comments

Omnis has two kinds of procedure comment. You can devote an entire line to a comment by making the first character a semicolon (`;`). You can also have inline comments. Each command contains a comment field in its parameter box. Omnis adds the comment at the end of the line, prefaced with a semicolon.

You should put a comment header in every procedure describing the basic function of the procedure; the more complex the procedure, the more comment lines you should add. You can also use empty lines to separate blocks of code graphically in a procedure.

> **Tip:** You should step back from a completed, working procedure and think to yourself, "What comments would another Omnis developer need to be able to understand what this code is doing and how it's doing it?"

### Procedure Prologs

In an environment with multiple developers and source control, you should adopt a strict standard of prologs for each procedure, and you should keep them up to date. A prolog with the author, date, purpose, input parameters, output data, and calling procedures will enable your colleagues to make sense of what you've done. As well, you can add a modification history to the procedure showing how it has changed over its lifetime. You should also make full use of the Version Control System. 

For example:

```omnis
; Author:      Joe Blyth
; Date:        January 1, 2001
; Purpose:     To retrieve a specific customer from the server
;
; Parameters:  customer identifier (key of CUSTOMERS table)
; Output:      F_CUSTOMERS record in CRB
; Used In:     M_Customer, M_Reports, M_Invoice
; Modification History:
; 2-Jan-1994 JB Rewrote SQL to improve performance
```

### Object Descriptions

You should make sure you enter descriptions for each object that you create (windows, menus, reports, file formats, and fields in file formats). When you get the prompt box to enter the object name, you will see a description field after the name field. You should enter a brief but understandable description of the nature of the object. Omnis displays these descriptions in the various places it displays the object names.