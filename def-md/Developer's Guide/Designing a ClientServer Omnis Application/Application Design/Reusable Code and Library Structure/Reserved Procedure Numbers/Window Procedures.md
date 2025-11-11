Reserved Procedure Numbers
It is a good idea to use standard procedure numbers for certain purposes.  Procedure 0 is almost always an
initialization procedure, while procedure 500 is usually a control procedure.  The following sections propose
some additional standards to follow in using window and menu procedures.

Window Procedures

You can have standard procedure numbers for the enter-data-mode commands.
(cid:73)(cid:32) These are not relevant for client/server programming for the

most part.

440
441
442
443
444
445

Previous
Find
Next
Edit
Insert
Delete

The next set of procedures are standard buttons:

446
447
450-469

OK
Cancel
Pushbutton-triggered procedures

The rest of the procedures are utilities of various sorts:

470-489
490
494

495

496

497
498
499
500

Reusable procedures
Close window procedure
Load Record procedure; things to do when building a record from
SQL or from a list
Hide/Show and Enable/Disable; standard procedure for handling
fields with parameters for the action to take
Security for testing access to the database and controlling button
enabling
Format variable declarations
Window-specific field validations
Window initialization procedure
Window control procedure, potentially calling a library menu
procedure for standard controls

