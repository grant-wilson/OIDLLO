# Reserved Procedure Numbers

It is a good idea to use standard procedure numbers for certain purposes. Procedure 0 is almost always an initialization procedure, while procedure 500 is usually a control procedure. The following sections propose some additional standards to follow in using window and menu procedures.

## Window Procedures

You can have standard procedure numbers for the enter-data-mode commands.

> **Note:** These are not relevant for client/server programming for the most part.

- **440** - Previous
- **441** - Find
- **442** - Next
- **443** - Edit
- **444** - Insert
- **445** - Delete

### Standard Buttons

The next set of procedures are standard buttons:

- **446** - OK
- **447** - Cancel
- **450-469** - Pushbutton-triggered procedures

### Utility Procedures

The rest of the procedures are utilities of various sorts:

- **470-489** - Reusable procedures
- **490** - Close window procedure
- **494** - Load Record procedure; things to do when building a record from SQL or from a list
- **495** - Hide/Show and Enable/Disable; standard procedure for handling fields with parameters for the action to take
- **496** - Security for testing access to the database and controlling button enabling
- **497** - Format variable declarations
- **498** - Window-specific field validations
- **499** - Window initialization procedure
- **500** - Window control procedure, potentially calling a library menu procedure for standard controls